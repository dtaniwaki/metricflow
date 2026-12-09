from __future__ import annotations

from metricflow_semantics.sql.sql_join_type import SqlJoinType

from metricflow.dataflow.builder.node_evaluator import JoinLinkableInstancesRecipe
from metricflow.dataflow.nodes.join_to_base import JoinDescription
from metricflow_semantic_interfaces.references import EntityReference

_LISTING = EntityReference("listing")
_PROPERTY = EntityReference("property")


def _recipe(right_join_on_entity: EntityReference | None) -> JoinLinkableInstancesRecipe:
    return JoinLinkableInstancesRecipe(
        node_to_join=None,  # type: ignore[arg-type]
        join_on_entity=_LISTING,
        right_join_on_entity=right_join_on_entity,
        satisfiable_linkable_specs=[],
        join_type=SqlJoinType.LEFT_OUTER,
        join_on_partition_dimensions=(),
        join_on_partition_time_dimensions=(),
    )


def _description(right_join_on_entity: EntityReference | None) -> JoinDescription:
    return JoinDescription(
        join_node=None,  # type: ignore[arg-type]
        join_on_entity=_LISTING,
        right_join_on_entity=right_join_on_entity,
        join_type=SqlJoinType.LEFT_OUTER,
        join_on_partition_dimensions=(),
        join_on_partition_time_dimensions=(),
    )


def test_same_entity_names_are_the_same_recipe() -> None:  # noqa: D103
    assert _recipe(_LISTING) == _recipe(None)
    assert _recipe(_LISTING).right_join_on_entity is None
    assert _recipe(_LISTING).right_entity == _LISTING


def test_different_entity_names_are_kept_in_the_recipe() -> None:  # noqa: D103
    assert _recipe(_PROPERTY) != _recipe(None)
    assert _recipe(_PROPERTY).right_entity == _PROPERTY


def test_same_entity_names_are_the_same_join_description() -> None:  # noqa: D103
    assert _description(_LISTING) == _description(None)
    assert _description(_LISTING).right_join_on_entity is None
    assert _description(_LISTING).right_entity == _LISTING


def test_different_entity_names_are_kept_in_the_join_description() -> None:  # noqa: D103
    assert _description(_PROPERTY) != _description(None)
    assert _description(_PROPERTY).right_entity == _PROPERTY
