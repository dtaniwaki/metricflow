from __future__ import annotations

import logging
import time
from collections.abc import Mapping

from metricflow_semantics.dag.id_prefix import StaticIdPrefix
from metricflow_semantics.dag.mf_dag import NodeId
from metricflow_semantics.specs.dimension_spec import DimensionSpec
from metricflow_semantics.specs.metric_spec import MetricSpec
from metricflow_semantics.specs.query_spec import MetricFlowQuerySpec

from metricflow.dataflow.builder.builder_cache import DataflowPlanBuilderCache
from metricflow.dataflow.dataflow_plan import DataflowPlan, DataflowPlanNode
from metricflow_semantic_interfaces.references import EntityReference
from tests_metricflow.fixtures.manifest_fixtures import MetricFlowEngineTestFixture, SemanticManifestSetup

logger = logging.getLogger(__name__)

ROLE_COUNT = 100
TIME_RATIO_BOUND = 200.0


def _query_spec(role_count: int) -> MetricFlowQuerySpec:
    return MetricFlowQuerySpec(
        metric_specs=(MetricSpec.create(element_name="bookings"),),
        dimension_specs=tuple(
            DimensionSpec(element_name="grade", entity_links=(EntityReference("listing"),), role=f"role_{index}")
            for index in range(role_count)
        ),
    )


def _role_bind_node_count(plan: DataflowPlan) -> int:
    role_bind_node_ids: set[NodeId] = set()
    visited_node_ids: set[NodeId] = set()
    pending: list[DataflowPlanNode] = [plan.sink_node]
    while pending:
        node = pending.pop()
        if node.node_id in visited_node_ids:
            continue
        visited_node_ids.add(node.node_id)
        if node.id_prefix() == StaticIdPrefix.DATAFLOW_NODE_ROLE_BIND_ID_PREFIX:
            role_bind_node_ids.add(node.node_id)
        pending.extend(node.parent_nodes)
    return len(role_bind_node_ids)


def test_plan_building_with_many_roles(  # noqa: D103
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
) -> None:
    fixture = mf_engine_test_fixture_mapping[SemanticManifestSetup.ROLE_MANIFEST]

    start_time = time.perf_counter()
    single_role_plan = fixture.dataflow_plan_builder.build_plan(_query_spec(1))
    single_role_seconds = time.perf_counter() - start_time

    start_time = time.perf_counter()
    many_roles_plan = fixture.dataflow_plan_builder.build_plan(_query_spec(ROLE_COUNT))
    many_roles_seconds = time.perf_counter() - start_time

    logger.info(
        f"Built a plan with 1 role in {single_role_seconds:.2f}s and with {ROLE_COUNT} roles in "
        f"{many_roles_seconds:.2f}s with {many_roles_plan.node_count} plan nodes."
    )
    assert _role_bind_node_count(single_role_plan) == 1
    assert _role_bind_node_count(many_roles_plan) == ROLE_COUNT
    assert many_roles_seconds < max(single_role_seconds, 0.05) * TIME_RATIO_BOUND


def test_role_bind_node_cache_is_bounded(  # noqa: D103
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
) -> None:
    fixture = mf_engine_test_fixture_mapping[SemanticManifestSetup.ROLE_MANIFEST]
    cache_size = 10
    cache = DataflowPlanBuilderCache(role_bind_node_cache_size=cache_size)
    dataflow_plan_builder = fixture.create_dataflow_plan_builder(cache)

    plan = dataflow_plan_builder.build_plan(_query_spec(ROLE_COUNT))

    assert _role_bind_node_count(plan) == ROLE_COUNT
    assert cache.role_bind_node_count == cache_size
