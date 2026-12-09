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
from metricflow_semantics.semantic_graph.lookups.manifest_object_lookup import ManifestObjectLookup
from metricflow_semantics.semantic_graph.model_id import SemanticModelId
from metricflow_semantics.toolkit.collections.ordered_set import MutableOrderedSet, OrderedSet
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


class SemanticModelJoinLookup:
    """Lookup for valid joins between semantic models."""

    @override
    def __init__(self, manifest_object_lookup: ManifestObjectLookup) -> None:
        self._model_id_to_lookup = manifest_object_lookup.model_id_to_lookup
        self._entity_identity_to_model_ids = manifest_object_lookup.entity_identity_to_model_ids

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
                        )
                    )
        return right_model_id_to_join_descriptors
