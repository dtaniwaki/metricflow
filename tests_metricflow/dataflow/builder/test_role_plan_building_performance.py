from __future__ import annotations

import logging
import time
from collections.abc import Mapping

from metricflow_semantics.specs.dimension_spec import DimensionSpec
from metricflow_semantics.specs.metric_spec import MetricSpec
from metricflow_semantics.specs.query_spec import MetricFlowQuerySpec

from metricflow_semantic_interfaces.references import EntityReference
from tests_metricflow.fixtures.manifest_fixtures import MetricFlowEngineTestFixture, SemanticManifestSetup

logger = logging.getLogger(__name__)

ROLE_COUNT = 100


def test_plan_building_with_many_roles(  # noqa: D103
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
) -> None:
    fixture = mf_engine_test_fixture_mapping[SemanticManifestSetup.ROLE_MANIFEST]
    dataflow_plan_builder = fixture.dataflow_plan_builder
    query_spec = MetricFlowQuerySpec(
        metric_specs=(MetricSpec.create(element_name="bookings"),),
        dimension_specs=tuple(
            DimensionSpec(element_name="grade", entity_links=(EntityReference("listing"),), role=f"role_{index}")
            for index in range(ROLE_COUNT)
        ),
    )

    start_time = time.perf_counter()
    plan = dataflow_plan_builder.build_plan(query_spec)
    elapsed_seconds = time.perf_counter() - start_time

    candidate_node_count = len(dataflow_plan_builder._role_bind_node_cache)
    logger.info(
        f"Built a plan with {ROLE_COUNT} roles in {elapsed_seconds:.2f}s with {candidate_node_count} role candidate "
        f"nodes and {plan.node_count} plan nodes."
    )
    assert candidate_node_count == ROLE_COUNT
