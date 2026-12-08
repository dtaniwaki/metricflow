from __future__ import annotations

from collections.abc import Mapping, Sequence

from _pytest.fixtures import FixtureRequest
from metricflow_semantics.sql.sql_join_type import SqlJoinType
from metricflow_semantics.test_helpers.config_helpers import MetricFlowTestConfiguration

from metricflow.dataflow.dataflow_plan import DataflowPlanNode
from metricflow.dataflow.nodes.join_to_base import JoinDescription, JoinOnEntitiesNode
from metricflow.dataflow.optimizer.source_scan.source_scan_optimizer import SourceScanOptimizer
from metricflow_semantic_interfaces.naming.keywords import METRIC_TIME_ELEMENT_NAME
from metricflow_semantic_interfaces.references import EntityReference
from tests_metricflow.dataflow.optimizer.source_scan.source_scan_optimizer_helpers import check_source_scan_optimization
from tests_metricflow.fixtures.manifest_fixtures import MetricFlowEngineTestFixture, SemanticManifestSetup


def _join_nodes(plan_node: DataflowPlanNode) -> Sequence[JoinOnEntitiesNode]:
    join_nodes = [plan_node] if isinstance(plan_node, JoinOnEntitiesNode) else []
    for parent_node in plan_node.parent_nodes:
        join_nodes.extend(_join_nodes(parent_node))
    return [node for node in join_nodes if isinstance(node, JoinOnEntitiesNode)]


def test_guest_and_host_joins_are_not_combined(  # noqa: D103
    request: FixtureRequest,
    mf_test_configuration: MetricFlowTestConfiguration,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
) -> None:
    fixture = mf_engine_test_fixture_mapping[SemanticManifestSetup.ROLE_MANIFEST]
    query_spec = fixture.query_parser.parse_and_validate_query(
        metric_names=("bookings_by_guests_in_ca", "bookings_by_hosts_in_ca"),
        group_by_names=(METRIC_TIME_ELEMENT_NAME,),
    ).query_spec
    dataflow_plan_builder = fixture.dataflow_plan_builder

    check_source_scan_optimization(
        request=request,
        mf_test_configuration=mf_test_configuration,
        dataflow_plan_builder=dataflow_plan_builder,
        query_spec=query_spec,
        expected_num_sources_in_unoptimized=4,
        expected_num_sources_in_optimized=4,
    )

    optimized_plan = SourceScanOptimizer().optimize(dataflow_plan_builder.build_plan(query_spec))
    joined_entity_names = sorted(
        join_description.join_on_entity.element_name
        for join_node in _join_nodes(optimized_plan.sink_node)
        for join_description in join_node.join_targets
        if join_description.join_on_entity is not None
    )
    assert joined_entity_names == ["guest", "host"]


def test_join_nodes_with_different_right_entity_are_not_functionally_identical(  # noqa: D103
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
) -> None:
    fixture = mf_engine_test_fixture_mapping[SemanticManifestSetup.ROLE_MANIFEST]
    left_node = fixture.read_node_mapping["bookings_source"]
    right_node = fixture.read_node_mapping["users_source"]

    def _join_node(right_entity_name: str) -> JoinOnEntitiesNode:
        return JoinOnEntitiesNode.create(
            left_node=left_node,
            join_targets=[
                JoinDescription(
                    join_node=right_node,
                    join_on_entity=EntityReference("guest"),
                    right_join_on_entity=EntityReference(right_entity_name),
                    join_type=SqlJoinType.LEFT_OUTER,
                    join_on_partition_dimensions=(),
                    join_on_partition_time_dimensions=(),
                )
            ],
        )

    assert _join_node("user").functionally_identical(_join_node("user"))
    assert not _join_node("user").functionally_identical(_join_node("home_listing"))
