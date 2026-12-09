from __future__ import annotations

import logging
from collections import defaultdict
from collections.abc import Mapping
from functools import cached_property

from metricflow_semantics.model.semantics.entity_join_validity import (
    EntityJoinEndpoint,
    EntityJoinType,
    EntityJoinValidator,
)
from metricflow_semantics.model.semantics.role_lookup import RoleEquivalenceClass
from metricflow_semantics.semantic_graph.lookups.manifest_object_lookup import ManifestObjectLookup
from metricflow_semantics.semantic_graph.model_id import SemanticModelId
from metricflow_semantics.toolkit.collections.ordered_set import FrozenOrderedSet, MutableOrderedSet, OrderedSet
from metricflow_semantics.toolkit.dataclass_helpers import fast_frozen_dataclass
from typing_extensions import override

from metricflow_semantic_interfaces.type_enums import EntityType

logger = logging.getLogger(__name__)


@fast_frozen_dataclass()
class JoinModelOnRightDescriptor:
    """How to join one semantic model onto another, using a specific entity and join type."""

    entity_name: str
    right_entity_name: str
    join_type: EntityJoinType
    # The role classes in which the right model's entity types make the join invalid.
    invalid_role_classes: FrozenOrderedSet[RoleEquivalenceClass]


@fast_frozen_dataclass()
class RoleOnlyJoinDescriptor:
    """How to join a semantic model with a role key, using an entity type that is only valid inside a role."""

    entity_name: str
    right_entity_name: str
    # The role-value class that the entity type applies to.
    role_class: RoleEquivalenceClass
    join_type: EntityJoinType


class SemanticModelJoinLookup:
    """Lookup for valid joins between semantic models."""

    @override
    def __init__(self, manifest_object_lookup: ManifestObjectLookup) -> None:
        self._model_id_to_lookup = manifest_object_lookup.model_id_to_lookup
        self._entity_identity_to_model_ids = manifest_object_lookup.entity_identity_to_model_ids
        self._role_lookup = manifest_object_lookup.role_lookup

    @cached_property
    def valid_join_to_entity_types(self) -> OrderedSet[EntityType]:
        """Returns the valid entity types that can be on the right side of a join."""
        return EntityJoinValidator.valid_right_entity_types()

    @cached_property
    def _model_id_to_has_validity_dimensions(self) -> Mapping[SemanticModelId, bool]:
        return {
            model_id: lookup.semantic_model.has_validity_dimensions
            for model_id, lookup in self._model_id_to_lookup.items()
        }

    def get_join_model_on_right_descriptors(
        self, left_model_id: SemanticModelId
    ) -> Mapping[SemanticModelId, OrderedSet[JoinModelOnRightDescriptor]]:
        """Return descriptors for semantic models that can be joined to `left_model_id`.

        The returned dict maps the ID of the semantic model on the right to the entities in the corresponding model
        that can be used as a join key.
        """
        right_model_id_to_join_descriptors: dict[
            SemanticModelId, MutableOrderedSet[JoinModelOnRightDescriptor]
        ] = defaultdict(MutableOrderedSet)
        left_model_lookup = self._model_id_to_lookup[left_model_id]
        left_model_has_validity_dimensions = self._model_id_to_has_validity_dimensions[left_model_id]
        for entity in left_model_lookup.semantic_model.entities:
            left_entity_name = entity.name
            left_entity_type = entity.type
            left_identity = entity.identity
            for right_model_id in self._entity_identity_to_model_ids[left_identity]:
                right_model_lookup = self._model_id_to_lookup[right_model_id]
                right_model_has_validity_dimension = self._model_id_to_has_validity_dimensions[right_model_id]
                for right_entity_name in right_model_lookup.entity_lookup.entity_identity_to_names[left_identity]:
                    right_entity_type = right_model_lookup.entity_lookup.entity_name_to_type[right_entity_name]

                    join_type = EntityJoinValidator.evaluate(
                        left=EntityJoinEndpoint(
                            entity_type=left_entity_type,
                            has_validity_dimensions=left_model_has_validity_dimensions,
                        ),
                        right=EntityJoinEndpoint(
                            entity_type=right_entity_type,
                            has_validity_dimensions=right_model_has_validity_dimension,
                        ),
                    )
                    if join_type is None:
                        continue

                    right_model_id_to_join_descriptors[right_model_id].add(
                        JoinModelOnRightDescriptor(
                            entity_name=left_entity_name,
                            right_entity_name=right_entity_name,
                            join_type=join_type,
                            invalid_role_classes=FrozenOrderedSet(
                                role_class
                                for role_class in self._role_lookup.equivalence_classes
                                if self._role_lookup.has_role_key(right_model_id.model_name)
                                and EntityJoinValidator.evaluate(
                                    left=EntityJoinEndpoint(
                                        entity_type=left_entity_type,
                                        has_validity_dimensions=left_model_has_validity_dimensions,
                                    ),
                                    right=EntityJoinEndpoint(
                                        entity_type=self._role_lookup.entity_type_in_class(
                                            right_model_id.model_name, right_entity_name, role_class
                                        ),
                                        has_validity_dimensions=right_model_has_validity_dimension,
                                    ),
                                )
                                is None
                            ),
                        )
                    )
        return right_model_id_to_join_descriptors

    def get_role_only_join_descriptors(
        self, left_model_id: SemanticModelId
    ) -> Mapping[SemanticModelId, OrderedSet[RoleOnlyJoinDescriptor]]:
        """Return descriptors for joins that are only valid with the entity types that a role provides.

        Joins that are valid without a role are not included as they are returned by
        `get_join_model_on_right_descriptors`.
        """
        right_model_id_to_descriptors: dict[SemanticModelId, MutableOrderedSet[RoleOnlyJoinDescriptor]] = defaultdict(
            MutableOrderedSet
        )
        role_lookup = self._role_lookup
        left_model_lookup = self._model_id_to_lookup[left_model_id]
        left_model_has_validity_dimensions = self._model_id_to_has_validity_dimensions[left_model_id]
        for entity in left_model_lookup.semantic_model.entities:
            for right_model_id in self._entity_identity_to_model_ids[entity.identity]:
                if right_model_id == left_model_id:
                    continue
                right_model_name = right_model_id.model_name
                if not role_lookup.has_role_key(right_model_name):
                    continue
                right_model_lookup = self._model_id_to_lookup[right_model_id]
                right_model_has_validity_dimension = self._model_id_to_has_validity_dimensions[right_model_id]
                left_endpoint = EntityJoinEndpoint(
                    entity_type=entity.type,
                    has_validity_dimensions=left_model_has_validity_dimensions,
                )
                for right_entity_name in right_model_lookup.entity_lookup.entity_identity_to_names[entity.identity]:
                    declared_right_endpoint = EntityJoinEndpoint(
                        entity_type=right_model_lookup.entity_lookup.entity_name_to_type[right_entity_name],
                        has_validity_dimensions=right_model_has_validity_dimension,
                    )
                    if EntityJoinValidator.evaluate(left=left_endpoint, right=declared_right_endpoint) is not None:
                        continue
                    for role_class in role_lookup.equivalence_classes:
                        join_type = EntityJoinValidator.evaluate(
                            left=left_endpoint,
                            right=EntityJoinEndpoint(
                                entity_type=role_lookup.entity_type_in_class(
                                    right_model_name, right_entity_name, role_class
                                ),
                                has_validity_dimensions=right_model_has_validity_dimension,
                            ),
                        )
                        if join_type is None:
                            continue
                        right_model_id_to_descriptors[right_model_id].add(
                            RoleOnlyJoinDescriptor(
                                entity_name=entity.name,
                                right_entity_name=right_entity_name,
                                role_class=role_class,
                                join_type=join_type,
                            )
                        )
        return right_model_id_to_descriptors

    def get_role_invalid_local_entities(
        self, model_id: SemanticModelId
    ) -> Mapping[str, FrozenOrderedSet[RoleEquivalenceClass]]:
        """Return the role classes in which an entity does not let a model's own dimensions be queried.

        These are the entities that can be on the right side of a join as declared, but not in the role class.
        """
        role_lookup = self._role_lookup
        model_name = model_id.model_name
        result: dict[str, FrozenOrderedSet[RoleEquivalenceClass]] = {}
        if not role_lookup.has_role_key(model_name):
            return result
        for entity in self._model_id_to_lookup[model_id].semantic_model.entities:
            if entity.type not in self.valid_join_to_entity_types:
                continue
            invalid_role_classes = FrozenOrderedSet(
                role_class
                for role_class in role_lookup.equivalence_classes
                if role_lookup.entity_type_in_class(model_name, entity.name, role_class)
                not in self.valid_join_to_entity_types
            )
            if len(invalid_role_classes) > 0:
                result[entity.name] = invalid_role_classes
        return result

    def get_role_only_local_entities(self, model_id: SemanticModelId) -> Mapping[RoleEquivalenceClass, OrderedSet[str]]:
        """Return the entities that let a model's own dimensions be queried, but only inside a role.

        These are the entities that can be on the right side of a join in a role, but not outside of it.
        """
        role_lookup = self._role_lookup
        model_name = model_id.model_name
        result: dict[RoleEquivalenceClass, MutableOrderedSet[str]] = defaultdict(MutableOrderedSet)
        if not role_lookup.has_role_key(model_name):
            return result
        for entity in self._model_id_to_lookup[model_id].semantic_model.entities:
            if entity.type in self.valid_join_to_entity_types:
                continue
            for role_class in role_lookup.equivalence_classes:
                role_type = role_lookup.entity_type_in_class(model_name, entity.name, role_class)
                if role_type in self.valid_join_to_entity_types:
                    result[role_class].add(entity.name)
        return result
