from __future__ import annotations

import itertools
from collections.abc import Mapping, Sequence
from datetime import datetime
from typing import Optional

import pytest
from metricflow_semantics.errors.error_classes import InvalidQueryException

from metricflow.engine.metricflow_engine import MetricFlowEngine, MetricFlowQueryRequest
from metricflow.protocols.sql_client import SqlClient
from tests_metricflow.fixtures.manifest_fixtures import MetricFlowEngineTestFixture, SemanticManifestSetup

_CLEANLINESS = "Dimension('listing__grade', role='cleanliness')"
_LOCATION = "Dimension('listing__grade', role='location')"


@pytest.fixture
def engine(  # noqa: D103
    create_source_tables: bool,
    sql_client: SqlClient,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
) -> MetricFlowEngine:
    return mf_engine_test_fixture_mapping[SemanticManifestSetup.ROLE_MANIFEST].metricflow_engine


def _rows(
    engine: MetricFlowEngine,
    group_by_names: Sequence[str],
    column_names: Sequence[str],
    metric_names: Sequence[str] = ("bookings",),
    where_constraints: Optional[Sequence[str]] = None,
) -> set[tuple[object, ...]]:
    result = engine.query(
        MetricFlowQueryRequest.create(
            metric_names=list(metric_names) if metric_names else None,
            group_by_names=list(group_by_names),
            where_constraints=list(where_constraints) if where_constraints else None,
        )
    )
    table = result.result_df
    assert table is not None
    column_indexes = [table.column_name_index(column_name) for column_name in column_names]
    return {
        tuple(table.get_cell_value(row_index, column_index) for column_index in column_indexes)
        for row_index in range(table.row_count)
    }


def test_two_roles(engine: MetricFlowEngine) -> None:  # noqa: D103
    rows = _rows(
        engine,
        (_CLEANLINESS, _LOCATION),
        ("listing__grade___cleanliness", "listing__grade___location", "bookings"),
    )

    assert rows == {("A", "B", 2), ("C", None, 2)}


def test_two_roles_and_the_unroled_item_coexist(engine: MetricFlowEngine) -> None:  # noqa: D103
    rows = _rows(
        engine,
        (_CLEANLINESS, _LOCATION, "listing__grade"),
        ("listing__grade", "listing__grade___cleanliness", "listing__grade___location", "bookings"),
    )

    assert rows == {("G1", "A", "B", 2), ("G2", "C", None, 2)}


def test_one_role_alone(engine: MetricFlowEngine) -> None:  # noqa: D103
    rows = _rows(engine, (_CLEANLINESS,), ("listing__grade___cleanliness", "bookings"))

    assert rows == {("A", 2), ("C", 2)}


def test_entity_role_and_key_role(engine: MetricFlowEngine) -> None:  # noqa: D103
    rows = _rows(
        engine,
        ("Dimension('guest__grade', role='cleanliness')", "host__home_state"),
        ("host__home_state", "guest__grade___cleanliness", "bookings"),
    )

    assert rows == {("tx", "A", 1), ("tx", "C", 1), ("ca", None, 1), ("ny", "A", 1)}


def test_time_dimension_with_role_and_grain(engine: MetricFlowEngine) -> None:  # noqa: D103
    rows = _rows(
        engine,
        ("TimeDimension('listing__scored_at', 'month', role='cleanliness')",),
        ("listing__scored_at__month___cleanliness", "bookings"),
    )

    assert rows == {(datetime(2020, 1, 1), 4)}


def test_roled_item_in_where_filter(engine: MetricFlowEngine) -> None:  # noqa: D103
    rows = _rows(
        engine,
        ("listing__country",),
        ("listing__country", "bookings"),
        where_constraints=(f"{{{{ {_CLEANLINESS} }}}} = 'A'",),
    )

    assert rows == {("us", 2)}


def test_dimension_only_with_only_a_roled_item(engine: MetricFlowEngine) -> None:  # noqa: D103
    rows = _rows(engine, (_CLEANLINESS,), ("listing__grade___cleanliness",), metric_names=())

    assert rows == {("A",), ("C",)}


def test_dimension_only_with_two_roles(engine: MetricFlowEngine) -> None:  # noqa: D103
    rows = _rows(
        engine,
        (_CLEANLINESS, _LOCATION),
        ("listing__grade___cleanliness", "listing__grade___location"),
        metric_names=(),
    )

    assert rows == {("A", "B"), ("C", None), (None, "D")}


def test_dimension_only_with_two_roles_does_not_depend_on_order(engine: MetricFlowEngine) -> None:  # noqa: D103
    rows = _rows(
        engine,
        (_LOCATION, _CLEANLINESS),
        ("listing__grade___location", "listing__grade___cleanliness"),
        metric_names=(),
    )

    assert rows == {("B", "A"), (None, "C"), ("D", None)}


@pytest.mark.parametrize("role_order", tuple(itertools.permutations(("cleanliness", "ambience", "noise"))))
def test_dimension_only_with_three_roles_does_not_depend_on_order(  # noqa: D103
    engine: MetricFlowEngine, role_order: tuple[str, ...]
) -> None:
    rows = _rows(
        engine,
        tuple(f"Dimension('listing__grade', role='{role}')" for role in role_order),
        tuple(f"listing__grade___{role}" for role in role_order),
        metric_names=(),
    )

    roles = ("cleanliness", "ambience", "noise")
    column_of_role = {role: index for index, role in enumerate(role_order)}
    assert {tuple(row[column_of_role[role]] for role in roles) for row in rows} == {
        ("A", None, None),
        ("C", None, None),
        (None, "E", "F"),
    }


@pytest.mark.parametrize("non_roleable_item", ("listing__country", "listing__score_kind"))
def test_role_on_an_item_that_does_not_accept_one(engine: MetricFlowEngine, non_roleable_item: str) -> None:
    """The key dimension always equals the role, so it does not accept one and is not suggested."""
    with pytest.raises(InvalidQueryException) as exception_info:
        engine.query(
            MetricFlowQueryRequest.create(
                metric_names=["bookings"],
                group_by_names=[f"Dimension('{non_roleable_item}', role='cleanliness')"],
            )
        )

    message = str(exception_info.value)
    assert "The role 'cleanliness' can't be used with the given input" in message
    suggestions = message.split("Items that accept a role")[1].split("Query Input")[0]
    assert "Dimension('listing__grade', role='cleanliness')" in suggestions
    assert "score_kind" not in suggestions
