from __future__ import annotations

import logging
from typing import Optional

from metricflow_semantics.toolkit.collections.ordered_set import FrozenOrderedSet, OrderedSet
from metricflow_semantics.toolkit.dataclass_helpers import fast_frozen_dataclass

from metricflow_semantic_interfaces.type_enums import EntityType

logger = logging.getLogger(__name__)


@fast_frozen_dataclass()
class EntityJoinType:
    """Describe a type of join between semantic models where entities are of the listed types."""

    left_entity_type: EntityType
    right_entity_type: EntityType


@fast_frozen_dataclass()
class EntityJoinEndpoint:
    """One side of a potential entity join."""

    # Type of the entity in the join being evaluated.
    entity_type: EntityType
    # Whether the semantic model of the entity has validity window dimensions.
    has_validity_dimensions: bool


class EntityJoinValidator:
    """Decides whether and how two entity endpoints can be joined."""

    _VALID_ENTITY_JOINS = frozenset(
        (
            EntityJoinType(left_entity_type=EntityType.PRIMARY, right_entity_type=EntityType.NATURAL),
            EntityJoinType(left_entity_type=EntityType.PRIMARY, right_entity_type=EntityType.PRIMARY),
            EntityJoinType(left_entity_type=EntityType.PRIMARY, right_entity_type=EntityType.UNIQUE),
            EntityJoinType(left_entity_type=EntityType.UNIQUE, right_entity_type=EntityType.NATURAL),
            EntityJoinType(left_entity_type=EntityType.UNIQUE, right_entity_type=EntityType.PRIMARY),
            EntityJoinType(left_entity_type=EntityType.UNIQUE, right_entity_type=EntityType.UNIQUE),
            EntityJoinType(left_entity_type=EntityType.FOREIGN, right_entity_type=EntityType.NATURAL),
            EntityJoinType(left_entity_type=EntityType.FOREIGN, right_entity_type=EntityType.PRIMARY),
            EntityJoinType(left_entity_type=EntityType.FOREIGN, right_entity_type=EntityType.UNIQUE),
            EntityJoinType(left_entity_type=EntityType.NATURAL, right_entity_type=EntityType.PRIMARY),
            EntityJoinType(left_entity_type=EntityType.NATURAL, right_entity_type=EntityType.UNIQUE),
        )
    )

    _INVALID_ENTITY_JOINS = frozenset(
        (
            EntityJoinType(left_entity_type=EntityType.PRIMARY, right_entity_type=EntityType.FOREIGN),
            EntityJoinType(left_entity_type=EntityType.UNIQUE, right_entity_type=EntityType.FOREIGN),
            EntityJoinType(left_entity_type=EntityType.FOREIGN, right_entity_type=EntityType.FOREIGN),
            EntityJoinType(left_entity_type=EntityType.NATURAL, right_entity_type=EntityType.FOREIGN),
            # Natural -> Natural joins are not allowed due to hidden fanout or missing value concerns with
            # multiple validity windows in play
            EntityJoinType(left_entity_type=EntityType.NATURAL, right_entity_type=EntityType.NATURAL),
        )
    )

    @staticmethod
    def evaluate(left: EntityJoinEndpoint, right: EntityJoinEndpoint) -> Optional[EntityJoinType]:
        """Return the join type if `right` can be joined onto `left`, otherwise None."""
        if left.has_validity_dimensions and right.has_validity_dimensions:
            # We cannot join two semantic models with validity dimensions due to concerns with unexpected fanout
            # due to the key structure of these semantic models. Applying multi-stage validity window filters can
            # also lead to unexpected removal of interim join keys. Note this will need to be updated if we enable
            # simple-metric inputs in such semantic models, since those will need to be converted to a different type
            # of semantic model to support measure computation.
            return None

        if right.entity_type is EntityType.NATURAL and not right.has_validity_dimensions:
            # There is no way to refine this to a single row per key, so we cannot support this join
            return None

        join_type = EntityJoinType(left_entity_type=left.entity_type, right_entity_type=right.entity_type)
        if join_type in EntityJoinValidator._VALID_ENTITY_JOINS:
            return join_type
        if join_type in EntityJoinValidator._INVALID_ENTITY_JOINS:
            return None
        raise RuntimeError(
            f"Join type not handled: left entity type {left.entity_type.value} "
            f"and right entity type {right.entity_type.value}"
        )

    @staticmethod
    def valid_right_entity_types() -> OrderedSet[EntityType]:
        """Return the entity types that can be on the right side of a join in some valid combination."""
        return FrozenOrderedSet(
            sorted(
                {join_type.right_entity_type for join_type in EntityJoinValidator._VALID_ENTITY_JOINS},
                key=lambda entity_type: entity_type.value,
            )
        )
