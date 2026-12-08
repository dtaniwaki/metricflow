from __future__ import annotations

from collections.abc import Mapping, Sequence

from metricflow_semantics.model.semantics.linkable_element import LinkableElementType
from metricflow_semantics.model.semantics.linkable_element_set_base import AnnotatedSpec
from metricflow_semantics.semantic_graph.attribute_resolution.group_by_item_set import GroupByItemSet
from metricflow_semantics.semantic_graph.model_id import SemanticModelId
from metricflow_semantics.specs.dimension_spec import DimensionSpec
from metricflow_semantics.specs.metric_spec import MetricSpec
from metricflow_semantics.specs.query_spec import MetricFlowQuerySpec
from metricflow_semantics.specs.where_filter.where_filter_spec import WhereFilterSpec
from metricflow_semantics.sql.sql_bind_parameters import SqlBindParameterSet

from metricflow.dataflow.dataflow_plan import DataflowPlanNode
from metricflow.dataflow.nodes.role_bind import RoleBindNode
from metricflow.dataflow.nodes.where_filter import WhereFilterNode
from metricflow.dataflow.optimizer.source_scan.source_scan_optimizer import SourceScanOptimizer
from metricflow.plan_conversion.node_processor import PredicatePushdownState, PreJoinNodeProcessor
from metricflow_semantic_interfaces.references import EntityReference
from tests_metricflow.fixtures.manifest_fixtures import MetricFlowEngineTestFixture, SemanticManifestSetup

SCORE_KIND = DimensionSpec(element_name="score_kind", entity_links=())


def _role_bind_nodes(node: DataflowPlanNode) -> Sequence[RoleBindNode]:
    found = [node] if isinstance(node, RoleBindNode) else []
    for parent_node in node.parent_nodes:
        found.extend(_role_bind_nodes(parent_node))
    return [found_node for found_node in found if isinstance(found_node, RoleBindNode)]


def test_role_bind_node_outputs_no_measures_and_tags_dimensions(  # noqa: D103
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
) -> None:
    fixture = mf_engine_test_fixture_mapping[SemanticManifestSetup.SIMPLE_MANIFEST]
    bookings_node = fixture.read_node_mapping["bookings_source"]
    key_spec = DimensionSpec(element_name="is_instant", entity_links=())
    role_bind_node = RoleBindNode.create(parent_node=bookings_node, key_dimension_spec=key_spec, role="x")
    assert role_bind_node.role_binding is not None

    parent_set = fixture.dataflow_plan_builder._node_data_set_resolver.get_output_data_set(bookings_node).instance_set
    output_set = fixture.dataflow_plan_builder._node_data_set_resolver.get_output_data_set(role_bind_node).instance_set

    assert len(parent_set.simple_metric_input_instances) > 0
    assert len(output_set.simple_metric_input_instances) == 0
    assert len(output_set.entity_instances) == len(parent_set.entity_instances)
    parent_dimension_names_without_key = [
        instance.spec.element_name
        for instance in parent_set.dimension_instances
        if instance.spec.element_name != key_spec.element_name
    ]
    assert len(parent_dimension_names_without_key) < len(parent_set.dimension_instances)
    assert [spec.element_name for spec in output_set.spec_set.dimension_specs] == parent_dimension_names_without_key
    assert all(spec.role == "x" for spec in output_set.spec_set.dimension_specs)
    assert all(spec.role == "x" for spec in output_set.spec_set.time_dimension_specs)


def test_role_bind_nodes_with_different_roles_are_not_functionally_identical(  # noqa: D103
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
) -> None:
    source_node = mf_engine_test_fixture_mapping[SemanticManifestSetup.ROLE_MANIFEST].read_node_mapping[
        "listing_scores_source"
    ]

    def _node(role: str) -> RoleBindNode:
        return RoleBindNode.create(parent_node=source_node, key_dimension_spec=SCORE_KIND, role=role)

    assert _node("cleanliness").functionally_identical(_node("cleanliness"))
    assert not _node("cleanliness").functionally_identical(_node("location"))
    assert not _node("cleanliness").functionally_identical(source_node)


def test_source_scan_optimizer_does_not_merge_joins_of_different_roles(  # noqa: D103
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
) -> None:
    fixture = mf_engine_test_fixture_mapping[SemanticManifestSetup.ROLE_MANIFEST]
    dataflow_plan_builder = fixture.dataflow_plan_builder
    query_spec = MetricFlowQuerySpec(
        metric_specs=(MetricSpec.create(element_name="bookings"), MetricSpec.create(element_name="views")),
        dimension_specs=(
            DimensionSpec(element_name="grade", entity_links=(EntityReference("listing"),), role="cleanliness"),
            DimensionSpec(element_name="grade", entity_links=(EntityReference("listing"),), role="location"),
        ),
    )

    plan = dataflow_plan_builder.build_plan(query_spec)
    optimized_plan = SourceScanOptimizer().optimize(plan)

    roles = [node.role for node in _role_bind_nodes(optimized_plan.sink_node)]
    assert set(roles) == {"cleanliness", "location"}
    assert len(roles) >= 2


def test_where_filters_with_roles_are_not_pushed_down(  # noqa: D103
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
) -> None:
    fixture = mf_engine_test_fixture_mapping[SemanticManifestSetup.ROLE_MANIFEST]
    grades_node = fixture.read_node_mapping["listing_grades_source"]
    scores_node = fixture.read_node_mapping["listing_scores_source"]
    role_bind_node = RoleBindNode.create(parent_node=scores_node, key_dimension_spec=SCORE_KIND, role="cleanliness")

    def _filter_spec(role: str | None, model_name: str) -> WhereFilterSpec:
        annotated_spec = AnnotatedSpec.create(
            element_type=LinkableElementType.DIMENSION,
            element_name="grade",
            properties=(),
            origin_model_ids=(SemanticModelId.get_instance(model_name),),
            derived_from_semantic_models=(),
            entity_links=(),
            metric_subquery_entity_links=None,
            time_grain=None,
            date_part=None,
            role=role,
            role_key="score_kind" if role is not None else None,
        )
        return WhereFilterSpec(
            where_sql="grade = 'A'",
            bind_parameters=SqlBindParameterSet(),
            element_set=GroupByItemSet.create(annotated_spec),
        )

    processor = PreJoinNodeProcessor(
        semantic_model_lookup=fixture.semantic_manifest_lookup.semantic_model_lookup,
        node_data_set_resolver=fixture.dataflow_plan_builder._node_data_set_resolver,
    )

    def _processed(filter_spec: WhereFilterSpec) -> Sequence[DataflowPlanNode]:
        return processor.apply_matching_filter_predicates(
            source_nodes=[grades_node, role_bind_node],
            predicate_pushdown_state=PredicatePushdownState.create(where_filter_specs=(filter_spec,)),
            metric_time_dimension_reference=fixture.dataflow_plan_builder._metric_time_dimension_reference,
        )

    unroled_result = _processed(_filter_spec(None, "listing_grades_source"))
    assert any(isinstance(node, WhereFilterNode) for node in unroled_result)

    role_result = _processed(_filter_spec("cleanliness", "listing_scores_source"))
    assert not any(isinstance(node, WhereFilterNode) for node in role_result)
