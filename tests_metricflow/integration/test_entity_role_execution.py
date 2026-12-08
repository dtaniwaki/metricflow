from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Optional

from metricflow.engine.metricflow_engine import MetricFlowQueryRequest
from tests_metricflow.fixtures.manifest_fixtures import MetricFlowEngineTestFixture, SemanticManifestSetup


def _query_rows(
    fixture: MetricFlowEngineTestFixture,
    metric_names: Sequence[str],
    group_by_names: Sequence[str],
) -> set[tuple[Optional[object], ...]]:
    result = fixture.metricflow_engine.query(
        MetricFlowQueryRequest.create(metric_names=list(metric_names), group_by_names=list(group_by_names))
    )
    assert result.result_df is not None
    table = result.result_df
    column_indexes = [table.column_name_index(name) for name in (*group_by_names, *metric_names)]
    return {
        tuple(table.get_cell_value(row_index, column_index) for column_index in column_indexes)
        for row_index in range(table.row_count)
    }


def test_guest_and_host_values_are_not_swapped(  # noqa: D103
    create_source_tables: bool,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
) -> None:
    fixture = mf_engine_test_fixture_mapping[SemanticManifestSetup.ROLE_MANIFEST]

    rows = _query_rows(fixture, ["bookings"], ["guest__home_state", "host__home_state"])

    assert rows == {
        ("ca", "ny", 1),
        ("ny", "tx", 1),
        ("tx", "ca", 1),
        ("ca", "tx", 1),
    }


def test_filters_on_guest_and_host_apply_to_their_own_entity(  # noqa: D103
    create_source_tables: bool,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
) -> None:
    fixture = mf_engine_test_fixture_mapping[SemanticManifestSetup.ROLE_MANIFEST]

    guest_rows = _query_rows(fixture, ["bookings_by_guests_in_ca"], [])
    host_rows = _query_rows(fixture, ["bookings_by_hosts_in_ca"], [])
    both_rows = _query_rows(fixture, ["bookings_by_guests_in_ca", "bookings_by_hosts_in_ca"], [])

    assert guest_rows == {(2,)}
    assert host_rows == {(1,)}
    assert both_rows == {(2, 1)}


def test_multi_hop_through_aliased_entities(  # noqa: D103
    create_source_tables: bool,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
) -> None:
    fixture = mf_engine_test_fixture_mapping[SemanticManifestSetup.ROLE_MANIFEST]

    rows = _query_rows(fixture, ["bookings"], ["guest__home_listing__country", "host__home_listing__country"])

    assert rows == {
        ("us", "ca", 1),
        ("ca", "us", 1),
        ("us", "us", 2),
    }
