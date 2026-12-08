from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, List, Optional

from metricflow_semantics.model.semantics.entity_join_validity import (
    EntityJoinEndpoint,
    EntityJoinType,
    EntityJoinValidator,
)

from metricflow_semantic_interfaces.protocols import Entity, SemanticModel
from metricflow_semantic_interfaces.references import (
    EntityReference,
    SemanticModelElementReference,
    SemanticModelReference,
)
from metricflow_semantic_interfaces.type_enums import EntityType

if TYPE_CHECKING:
    from metricflow_semantics.model.semantics.semantic_model_lookup import SemanticModelLookup

MAX_JOIN_HOPS = 2


@dataclass(frozen=True)
class SemanticModelEntityJoin:
    """How to join one semantic model onto another, using a specific entity and join type."""

    right_semantic_model_reference: SemanticModelReference
    entity_reference: EntityReference
    join_type: EntityJoinType


@dataclass(frozen=True)
class SemanticModelLink:
    """The valid join path to link two semantic models. Might include multiple joins."""

    left_semantic_model_reference: SemanticModelReference
    join_path: List[SemanticModelEntityJoin]


class SemanticModelJoinEvaluator:
    """Checks to see if a join between two semantic models should be allowed."""

    def __init__(self, semantic_model_lookup: SemanticModelLookup) -> None:  # noqa: D107
        self._semantic_model_lookup = semantic_model_lookup

    def get_valid_semantic_model_entity_join_type(
        self,
        left_semantic_model_reference: SemanticModelReference,
        right_semantic_model_reference: SemanticModelReference,
        on_entity_reference: EntityReference,
        right_on_entity_reference: Optional[EntityReference] = None,
        right_role: Optional[str] = None,
    ) -> Optional[EntityJoinType]:
        """Get valid join type used to join semantic models on given entity, if exists.

        `right_on_entity_reference` is the entity in the right model when its name differs from the one on the left.
        `right_role` is the role value that the right model is restricted to, which can change its entity types.
        """
        left_entity = self._semantic_model_lookup.get_entity_in_semantic_model(
            SemanticModelElementReference.create_from_references(left_semantic_model_reference, on_entity_reference)
        )

        right_entity = self._semantic_model_lookup.get_entity_in_semantic_model(
            SemanticModelElementReference.create_from_references(
                right_semantic_model_reference,
                right_on_entity_reference if right_on_entity_reference is not None else on_entity_reference,
            )
        )
        if left_entity is None or right_entity is None:
            return None
        if left_entity.identity != right_entity.identity:
            return None

        left_semantic_model = self._semantic_model_lookup.get_by_reference(left_semantic_model_reference)
        right_semantic_model = self._semantic_model_lookup.get_by_reference(right_semantic_model_reference)
        assert left_semantic_model, "Type refinement. If you see this error something has refactored wrongly"
        assert right_semantic_model, "Type refinement. If you see this error something has refactored wrongly"

        return EntityJoinValidator.evaluate(
            left=EntityJoinEndpoint(
                entity_type=left_entity.type,
                has_validity_dimensions=left_semantic_model.has_validity_dimensions,
            ),
            right=EntityJoinEndpoint(
                entity_type=self._right_entity_type_in_role(right_semantic_model, right_entity, right_role),
                has_validity_dimensions=right_semantic_model.has_validity_dimensions,
            ),
        )

    @staticmethod
    def _right_entity_type_in_role(
        right_semantic_model: SemanticModel, right_entity: Entity, right_role: Optional[str]
    ) -> EntityType:
        """The type of the entity in the right model, given the role the model is restricted to."""
        role_key = right_semantic_model.role_key
        if right_role is None or role_key is None:
            return right_entity.type
        for role_key_entity in role_key.entities:
            if role_key_entity.entity != right_entity.name:
                continue
            for role_type in role_key_entity.role_types:
                if role_type.role == right_role:
                    return role_type.type
            if role_key_entity.type is not None:
                return role_key_entity.type
        return right_entity.type

    def is_valid_semantic_model_join(
        self,
        left_semantic_model_reference: SemanticModelReference,
        right_semantic_model_reference: SemanticModelReference,
        on_entity_reference: EntityReference,
        right_on_entity_reference: Optional[EntityReference] = None,
        right_role: Optional[str] = None,
    ) -> bool:
        """Return true if we should allow a join with the given parameters to resolve a query."""
        return (
            self.get_valid_semantic_model_entity_join_type(
                left_semantic_model_reference=left_semantic_model_reference,
                right_semantic_model_reference=right_semantic_model_reference,
                on_entity_reference=on_entity_reference,
                right_on_entity_reference=right_on_entity_reference,
                right_role=right_role,
            )
            is not None
        )
