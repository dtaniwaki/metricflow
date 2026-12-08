from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Optional

from metricflow_semantics.specs.dimension_spec import DimensionSpec
from metricflow_semantics.specs.metric_spec import MetricSpec
from metricflow_semantics.specs.query_spec import MetricFlowQuerySpec

from metricflow.plan_conversion.to_sql_plan.dataflow_to_sql import SqlOptimizationLevel
from metricflow.protocols.sql_client import SqlClient
from metricflow_semantic_interfaces.references import EntityReference
from tests_metricflow.fixtures.manifest_fixtures import MetricFlowEngineTestFixture, SemanticManifestSetup


def _dimension(links: tuple[str, ...], role: Optional[str]) -> DimensionSpec:
    return DimensionSpec(element_name="grade", entity_links=tuple(EntityReference(link) for link in links), role=role)


def _query_rows(
    fixture: MetricFlowEngineTestFixture,
    sql_client: SqlClient,
    dimension_specs: Sequence[DimensionSpec],
) -> set[tuple[Optional[object], ...]]:
    query_spec = MetricFlowQuerySpec(
        metric_specs=(MetricSpec.create(element_name="bookings"),),
        dimension_specs=tuple(dimension_specs),
    )
    plan = fixture.dataflow_plan_builder.build_plan(query_spec)
    sql_plan = fixture.dataflow_to_sql_converter.convert_to_sql_plan(
        sql_engine_type=sql_client.sql_engine_type,
        dataflow_plan_node=plan.sink_node,
        optimization_level=SqlOptimizationLevel.default_level(),
    ).sql_plan
    rendered = sql_client.sql_plan_renderer.render_sql_plan(sql_plan)
    table = sql_client.query(rendered.sql, rendered.bind_parameter_set)
    column_names = [spec.dunder_name for spec in dimension_specs] + ["bookings"]
    column_indexes = [table.column_name_index(name) for name in column_names]
    return {
        tuple(table.get_cell_value(row_index, column_index) for column_index in column_indexes)
        for row_index in range(table.row_count)
    }


def test_values_are_selected_per_role(  # noqa: D103
    create_source_tables: bool,
    sql_client: SqlClient,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
) -> None:
    fixture = mf_engine_test_fixture_mapping[SemanticManifestSetup.ROLE_MANIFEST]

    rows = _query_rows(
        fixture,
        sql_client,
        (_dimension(("listing",), "cleanliness"), _dimension(("listing",), "location")),
    )

    assert rows == {("A", "B", 2), ("C", None, 2)}


def test_roled_and_unroled_dimensions_coexist(  # noqa: D103
    create_source_tables: bool,
    sql_client: SqlClient,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
) -> None:
    fixture = mf_engine_test_fixture_mapping[SemanticManifestSetup.ROLE_MANIFEST]

    rows = _query_rows(
        fixture,
        sql_client,
        (_dimension(("listing",), None), _dimension(("listing",), "cleanliness"), _dimension(("listing",), "location")),
    )

    assert rows == {("G1", "A", "B", 2), ("G2", "C", None, 2)}


def test_entity_role_and_key_role_are_composed(  # noqa: D103
    create_source_tables: bool,
    sql_client: SqlClient,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
) -> None:
    fixture = mf_engine_test_fixture_mapping[SemanticManifestSetup.ROLE_MANIFEST]

    rows = _query_rows(
        fixture,
        sql_client,
        (_dimension(("guest",), "cleanliness"), _dimension(("guest",), "location")),
    )

    assert rows == {("A", "B", 2), ("C", None, 1), (None, "D", 1)}


def test_role_on_last_hop_of_multi_hop(  # noqa: D103
    create_source_tables: bool,
    sql_client: SqlClient,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
) -> None:
    fixture = mf_engine_test_fixture_mapping[SemanticManifestSetup.ROLE_MANIFEST]

    rows = _query_rows(fixture, sql_client, (_dimension(("guest", "home_listing"), "location"),))

    assert rows == {("B", 3), (None, 1)}
