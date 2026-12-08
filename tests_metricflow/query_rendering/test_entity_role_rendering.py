from __future__ import annotations

from collections.abc import Mapping

import pytest
from _pytest.fixtures import FixtureRequest
from metricflow_semantics.test_helpers.config_helpers import MetricFlowTestConfiguration

from metricflow.protocols.sql_client import SqlClient
from tests_metricflow.fixtures.manifest_fixtures import MetricFlowEngineTestFixture, SemanticManifestSetup
from tests_metricflow.query_rendering.compare_rendered_query import render_and_check


def _render_and_check_group_by(
    request: FixtureRequest,
    mf_test_configuration: MetricFlowTestConfiguration,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
    sql_client: SqlClient,
    group_by_names: list[str],
) -> None:
    fixture = mf_engine_test_fixture_mapping[SemanticManifestSetup.ROLE_MANIFEST]
    render_and_check(
        request=request,
        mf_test_configuration=mf_test_configuration,
        dataflow_to_sql_converter=fixture.dataflow_to_sql_converter,
        sql_client=sql_client,
        dataflow_plan_builder=fixture.dataflow_plan_builder,
        query_spec=fixture.query_parser.parse_and_validate_query(
            metric_names=["bookings"],
            group_by_names=group_by_names,
        ).query_spec,
    )


@pytest.mark.sql_engine_snapshot
@pytest.mark.duckdb_only
def test_entity_role_single_alias(  # noqa: D103
    request: FixtureRequest,
    mf_test_configuration: MetricFlowTestConfiguration,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
    sql_client: SqlClient,
) -> None:
    _render_and_check_group_by(
        request, mf_test_configuration, mf_engine_test_fixture_mapping, sql_client, ["guest__home_state"]
    )


@pytest.mark.sql_engine_snapshot
@pytest.mark.duckdb_only
def test_entity_role_two_aliases_of_one_entity(  # noqa: D103
    request: FixtureRequest,
    mf_test_configuration: MetricFlowTestConfiguration,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
    sql_client: SqlClient,
) -> None:
    _render_and_check_group_by(
        request,
        mf_test_configuration,
        mf_engine_test_fixture_mapping,
        sql_client,
        ["guest__home_state", "host__home_state"],
    )


@pytest.mark.sql_engine_snapshot
@pytest.mark.duckdb_only
def test_entity_role_multi_hop_through_alias(  # noqa: D103
    request: FixtureRequest,
    mf_test_configuration: MetricFlowTestConfiguration,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
    sql_client: SqlClient,
) -> None:
    _render_and_check_group_by(
        request, mf_test_configuration, mf_engine_test_fixture_mapping, sql_client, ["guest__home_listing__country"]
    )


@pytest.mark.sql_engine_snapshot
@pytest.mark.duckdb_only
def test_entity_role_multi_hop_through_two_aliases(  # noqa: D103
    request: FixtureRequest,
    mf_test_configuration: MetricFlowTestConfiguration,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
    sql_client: SqlClient,
) -> None:
    _render_and_check_group_by(
        request,
        mf_test_configuration,
        mf_engine_test_fixture_mapping,
        sql_client,
        ["guest__home_listing__country", "host__home_listing__country"],
    )
