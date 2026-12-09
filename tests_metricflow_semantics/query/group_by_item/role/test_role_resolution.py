from __future__ import annotations

from typing import Optional, Sequence

from metricflow_semantics.model.linkable_element_property import GroupByItemProperty
from metricflow_semantics.model.semantic_manifest_lookup import SemanticManifestLookup
from metricflow_semantics.naming.object_builder_scheme import ObjectBuilderNamingScheme
from metricflow_semantics.query.group_by_item.filter_spec_resolution.filter_location import WhereFilterLocation
from metricflow_semantics.query.group_by_item.group_by_item_resolver import GroupByItemResolution, GroupByItemResolver
from metricflow_semantics.query.group_by_item.resolution_dag.dag_builder import GroupByItemResolutionDagBuilder
from metricflow_semantics.query.group_by_item.resolution_dag.resolution_nodes.query_resolution_node import (
    QueryGroupByItemResolutionNode,
)
from metricflow_semantics.query.issues.group_by_item_resolver.invalid_role import (
    InvalidRoleIssue,
    InvalidRoleReason,
)
from metricflow_semantics.query.issues.group_by_item_resolver.no_matching_items_for_simple_metric import (
    NoMatchingItemsForSimpleMetric,
)
from metricflow_semantics.query.suggestion_generator import QueryItemSuggestionGenerator
from metricflow_semantics.specs.dimension_spec import DimensionSpec
from metricflow_semantics.specs.patterns.entity_link_pattern import (
    EntityLinkPattern,
    ParameterSetField,
    SpecPatternParameterSet,
)
from metricflow_semantics.specs.patterns.spec_pattern import SpecPattern
from metricflow_semantics.specs.query_param_implementations import DimensionOrEntityParameter
from metricflow_semantics.specs.time_dimension_spec import TimeDimensionSpec

from metricflow_semantic_interfaces.references import EntityReference, MetricReference
from metricflow_semantic_interfaces.type_enums import DatePart, TimeGranularity


def _resolver(
    lookup: SemanticManifestLookup, metric_names: Sequence[str]
) -> tuple[GroupByItemResolver, QueryGroupByItemResolutionNode]:
    dag = GroupByItemResolutionDagBuilder(manifest_lookup=lookup).build(
        metric_references=tuple(MetricReference(metric_name) for metric_name in metric_names),
        where_filter_intersection=None,
    )
    sink_node = dag.sink_node
    assert isinstance(sink_node, QueryGroupByItemResolutionNode)
    return GroupByItemResolver(manifest_lookup=lookup, resolution_dag=dag), sink_node


def _resolve_for_querying(
    lookup: SemanticManifestLookup, metric_names: Sequence[str], input_str: str
) -> GroupByItemResolution:
    resolver, _ = _resolver(lookup, metric_names)
    return resolver.resolve_matching_item_for_querying(
        spec_pattern=ObjectBuilderNamingScheme().spec_pattern(input_str, semantic_manifest_lookup=lookup),
        suggestion_generator=QueryItemSuggestionGenerator(
            input_naming_scheme=ObjectBuilderNamingScheme(),
            input_str=input_str,
            candidate_filters=QueryItemSuggestionGenerator.GROUP_BY_ITEM_CANDIDATE_FILTERS,
        ),
    )


def _invalid_role_issue(resolution: GroupByItemResolution) -> InvalidRoleIssue:
    assert resolution.spec is None
    assert len(resolution.issue_set.issues) == 1
    issue = resolution.issue_set.issues[0]
    assert isinstance(issue, InvalidRoleIssue)
    return issue


def test_dimension_with_role(sg_06_role_key_manifest_lookup: SemanticManifestLookup) -> None:  # noqa: D103
    resolution = _resolve_for_querying(
        sg_06_role_key_manifest_lookup, ["bookings"], "Dimension('listing__score_value', role='peer')"
    )

    assert resolution.spec == DimensionSpec(
        element_name="score_value", entity_links=(EntityReference("listing"),), role="peer"
    )
    assert resolution.spec.dunder_name == "listing__score_value___peer"  # type: ignore[union-attr]
    annotated_spec = resolution.linkable_element_set.annotated_specs[0]
    assert annotated_spec.role == "peer"
    assert annotated_spec.role_key == "score_kind"
    assert GroupByItemProperty.ROLE_ONLY in annotated_spec.property_set
    assert not resolution.issue_set.has_errors


def test_unroled_input_does_not_see_role_only_items(  # noqa: D103
    sg_06_role_key_manifest_lookup: SemanticManifestLookup,
) -> None:
    resolution = _resolve_for_querying(
        sg_06_role_key_manifest_lookup, ["bookings"], "Dimension('listing__score_value')"
    )

    assert resolution.spec is None
    assert isinstance(resolution.issue_set.issues[0], NoMatchingItemsForSimpleMetric)


def test_item_that_does_not_need_the_role_for_the_join(  # noqa: D103
    sg_06_role_key_manifest_lookup: SemanticManifestLookup,
) -> None:
    resolution = _resolve_for_querying(
        sg_06_role_key_manifest_lookup, ["scores_recorded"], "Dimension('score__score_value', role='peer')"
    )

    assert resolution.spec == DimensionSpec(
        element_name="score_value", entity_links=(EntityReference("score"),), role="peer"
    )
    assert GroupByItemProperty.ROLE_ONLY not in resolution.linkable_element_set.annotated_specs[0].property_set


def test_time_dimension_with_grain_and_role(  # noqa: D103
    sg_06_role_key_manifest_lookup: SemanticManifestLookup,
) -> None:
    resolution = _resolve_for_querying(
        sg_06_role_key_manifest_lookup, ["bookings"], "TimeDimension('listing__scored_at', 'month', role='peer')"
    )

    spec = resolution.spec
    assert isinstance(spec, TimeDimensionSpec)
    assert spec.role == "peer"
    assert spec.time_granularity is not None
    assert spec.time_granularity.base_granularity is TimeGranularity.MONTH
    assert spec.dunder_name == "listing__scored_at__month___peer"
    assert resolution.linkable_element_set.annotated_specs[0].role == "peer"


def test_time_dimension_default_grain_with_role(  # noqa: D103
    sg_06_role_key_manifest_lookup: SemanticManifestLookup,
) -> None:
    resolution = _resolve_for_querying(
        sg_06_role_key_manifest_lookup, ["bookings"], "TimeDimension('listing__scored_at', role='peer')"
    )

    spec = resolution.spec
    assert isinstance(spec, TimeDimensionSpec)
    assert spec.role == "peer"
    assert spec.time_granularity is not None
    assert spec.time_granularity.base_granularity is TimeGranularity.DAY


def test_time_dimension_date_part_with_role(  # noqa: D103
    sg_06_role_key_manifest_lookup: SemanticManifestLookup,
) -> None:
    resolution = _resolve_for_querying(
        sg_06_role_key_manifest_lookup,
        ["bookings"],
        "TimeDimension('listing__scored_at', date_part_name='year', role='peer')",
    )

    spec = resolution.spec
    assert isinstance(spec, TimeDimensionSpec)
    assert spec.role == "peer"
    assert spec.date_part is DatePart.YEAR


def test_role_on_last_hop_of_a_multi_hop_path(  # noqa: D103
    sg_06_role_key_manifest_lookup: SemanticManifestLookup,
) -> None:
    resolution = _resolve_for_querying(
        sg_06_role_key_manifest_lookup,
        ["bookings"],
        "Dimension('owner__owner_rating', entity_path=['listing'], role='peer')",
    )

    assert resolution.spec == DimensionSpec(
        element_name="owner_rating", entity_links=(EntityReference("listing"), EntityReference("owner")), role="peer"
    )
    annotated_spec = resolution.linkable_element_set.annotated_specs[0]
    assert annotated_spec.role_key == "owner_score_kind"
    assert GroupByItemProperty.MULTI_HOP in annotated_spec.property_set


def test_role_with_two_metrics(sg_06_role_key_manifest_lookup: SemanticManifestLookup) -> None:  # noqa: D103
    resolution = _resolve_for_querying(
        sg_06_role_key_manifest_lookup, ["bookings", "views"], "Dimension('listing__score_value', role='peer')"
    )

    assert resolution.spec == DimensionSpec(
        element_name="score_value", entity_links=(EntityReference("listing"),), role="peer"
    )
    assert resolution.linkable_element_set.annotated_specs[0].role == "peer"


def test_values_outside_a_dynamic_role_key_are_accepted(  # noqa: D103
    sg_06_role_key_manifest_lookup: SemanticManifestLookup,
) -> None:
    for role in ("never_declared", "another_one", "peer"):
        resolution = _resolve_for_querying(
            sg_06_role_key_manifest_lookup,
            ["bookings"],
            f"Dimension('owner__owner_rating', entity_path=['listing'], role='{role}')",
        )
        assert resolution.spec is not None and resolution.spec.role == role


def test_declared_role_uses_its_own_entity_type(sg_06_role_key_manifest_lookup: SemanticManifestLookup) -> None:
    """The `special` role makes the listing entity foreign, so the join is not valid."""
    resolution = _resolve_for_querying(
        sg_06_role_key_manifest_lookup, ["bookings"], "Dimension('listing__score_value', role='special')"
    )

    assert resolution.spec is None
    assert isinstance(resolution.issue_set.issues[0], NoMatchingItemsForSimpleMetric)

    local_resolution = _resolve_for_querying(
        sg_06_role_key_manifest_lookup, ["scores_recorded"], "Dimension('score__score_value', role='special')"
    )
    assert local_resolution.spec is not None and local_resolution.spec.role == "special"


def test_role_and_no_role_resolve_to_different_specs(  # noqa: D103
    sg_06_role_key_manifest_lookup: SemanticManifestLookup,
) -> None:
    with_role = _resolve_for_querying(
        sg_06_role_key_manifest_lookup, ["scores_recorded"], "Dimension('score__score_value', role='peer')"
    )
    without_role = _resolve_for_querying(
        sg_06_role_key_manifest_lookup, ["scores_recorded"], "Dimension('score__score_value')"
    )

    assert with_role.spec is not None and without_role.spec is not None
    assert with_role.spec != without_role.spec
    assert with_role.spec == without_role.spec.with_role("peer")  # type: ignore[attr-defined]


def test_role_without_metrics(sg_06_role_key_manifest_lookup: SemanticManifestLookup) -> None:  # noqa: D103
    resolution = _resolve_for_querying(
        sg_06_role_key_manifest_lookup, [], "Dimension('score__score_value', role='peer')"
    )

    assert resolution.spec == DimensionSpec(
        element_name="score_value", entity_links=(EntityReference("score"),), role="peer"
    )


def _assert_invalid_role(
    resolution: GroupByItemResolution, reason: InvalidRoleReason, expected_suggestion_prefix: Optional[str]
) -> None:
    issue = _invalid_role_issue(resolution)
    assert issue.reason is reason
    assert issue.role == "peer"
    if expected_suggestion_prefix is None:
        return
    assert len(issue.suggestions) > 0
    assert any(suggestion.startswith(expected_suggestion_prefix) for suggestion in issue.suggestions), issue.suggestions
    assert all("role='peer'" in suggestion for suggestion in issue.suggestions), issue.suggestions


def test_error_item_is_not_roleable(sg_06_role_key_manifest_lookup: SemanticManifestLookup) -> None:  # noqa: D103
    resolution = _resolve_for_querying(
        sg_06_role_key_manifest_lookup, ["bookings"], "Dimension('listing__country', role='peer')"
    )

    _assert_invalid_role(resolution, InvalidRoleReason.NOT_ROLEABLE, "Dimension('listing__score_value'")
    assert not any("country" in suggestion for suggestion in resolution.issue_set.issues[0].suggestions)  # type: ignore[attr-defined]


def test_error_role_on_metric_time(sg_06_role_key_manifest_lookup: SemanticManifestLookup) -> None:  # noqa: D103
    resolution = _resolve_for_querying(
        sg_06_role_key_manifest_lookup, ["bookings"], "TimeDimension('metric_time', role='peer')"
    )

    _assert_invalid_role(resolution, InvalidRoleReason.METRIC_TIME, "TimeDimension('listing__scored_at'")


def test_error_role_on_time_dimension_of_a_model_without_role_key(  # noqa: D103
    sg_06_role_key_manifest_lookup: SemanticManifestLookup,
) -> None:
    resolution = _resolve_for_querying(
        sg_06_role_key_manifest_lookup, ["bookings"], "TimeDimension('booking__booking_time', 'day', role='peer')"
    )

    _assert_invalid_role(resolution, InvalidRoleReason.NOT_ROLEABLE, "TimeDimension('listing__scored_at'")


def test_error_role_on_entity(sg_06_role_key_manifest_lookup: SemanticManifestLookup) -> None:
    """The query syntax rejects roles on entities, but the Python API accepts a name without a type."""
    resolver, _ = _resolver(sg_06_role_key_manifest_lookup, ["bookings"])
    input_str = "Entity('listing')"
    spec_pattern = (
        DimensionOrEntityParameter(name="listing", role="peer")
        .query_resolver_input(sg_06_role_key_manifest_lookup)
        .spec_pattern
    )

    resolution = resolver.resolve_matching_item_for_querying(
        spec_pattern=spec_pattern,
        suggestion_generator=QueryItemSuggestionGenerator(
            input_naming_scheme=ObjectBuilderNamingScheme(),
            input_str=input_str,
            candidate_filters=QueryItemSuggestionGenerator.GROUP_BY_ITEM_CANDIDATE_FILTERS,
        ),
    )

    _assert_invalid_role(resolution, InvalidRoleReason.ENTITY, "Dimension('listing__score_value'")


def test_error_role_on_group_by_metric(sg_06_role_key_manifest_lookup: SemanticManifestLookup) -> None:
    """Group-by metrics can only be used in filters, and the syntax for them does not accept a role."""
    resolver, sink_node = _resolver(sg_06_role_key_manifest_lookup, ["bookings"])
    spec_pattern: SpecPattern = EntityLinkPattern(
        SpecPatternParameterSet.from_parameters(
            fields_to_compare=(
                ParameterSetField.ELEMENT_NAME,
                ParameterSetField.ENTITY_LINKS,
                ParameterSetField.METRIC_SUBQUERY_ENTITY_LINKS,
            ),
            element_name="scores_recorded",
            entity_links=(EntityReference("listing"),),
            metric_subquery_entity_links=(EntityReference("listing"),),
            role="peer",
        )
    )

    resolution = resolver.resolve_matching_item_for_filters(
        input_str="Metric('scores_recorded', group_by=['listing'])",
        spec_pattern=spec_pattern,
        resolution_node=sink_node,
        filter_location=WhereFilterLocation.for_query(sink_node.metrics_in_query),
    )

    _assert_invalid_role(resolution, InvalidRoleReason.GROUP_BY_METRIC, "Dimension('listing__score_value'")


def test_filter_resolution_returns_role_bearing_specs(  # noqa: D103
    sg_06_role_key_manifest_lookup: SemanticManifestLookup,
) -> None:
    resolver, sink_node = _resolver(sg_06_role_key_manifest_lookup, ["bookings"])
    input_str = "Dimension('listing__score_value', role='peer')"

    resolution = resolver.resolve_matching_item_for_filters(
        input_str=input_str,
        spec_pattern=ObjectBuilderNamingScheme().spec_pattern(
            input_str, semantic_manifest_lookup=sg_06_role_key_manifest_lookup
        ),
        resolution_node=sink_node,
        filter_location=WhereFilterLocation.for_query(sink_node.metrics_in_query),
    )

    assert resolution.spec == DimensionSpec(
        element_name="score_value", entity_links=(EntityReference("listing"),), role="peer"
    )
    assert resolution.linkable_element_set.annotated_specs[0].role == "peer"


def test_filter_role_error_has_suggestions(  # noqa: D103
    sg_06_role_key_manifest_lookup: SemanticManifestLookup,
) -> None:
    resolver, sink_node = _resolver(sg_06_role_key_manifest_lookup, ["bookings"])
    input_str = "Dimension('listing__country', role='peer')"

    resolution = resolver.resolve_matching_item_for_filters(
        input_str=input_str,
        spec_pattern=ObjectBuilderNamingScheme().spec_pattern(
            input_str, semantic_manifest_lookup=sg_06_role_key_manifest_lookup
        ),
        resolution_node=sink_node,
        filter_location=WhereFilterLocation.for_query(sink_node.metrics_in_query),
    )

    _assert_invalid_role(resolution, InvalidRoleReason.NOT_ROLEABLE, "Dimension('listing__score_value'")
