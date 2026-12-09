from __future__ import annotations

from typing import Mapping

from metricflow_semantics.model.semantic_manifest_lookup import SemanticManifestLookup
from metricflow_semantics.model.semantics.element_filter import GroupByItemSetFilter
from metricflow_semantics.model.semantics.linkable_element_set_base import AnnotatedSpec
from metricflow_semantics.model.semantics.role_lookup import UNDECLARED_ROLE_CLASS, RoleEquivalenceClass
from metricflow_semantics.naming.object_builder_scheme import ObjectBuilderNamingScheme
from metricflow_semantics.query.group_by_item.group_by_item_resolver import GroupByItemResolution
from metricflow_semantics.query.issues.group_by_item_resolver.invalid_role import (
    InvalidRoleIssue,
    InvalidRoleReason,
)
from metricflow_semantics.query.suggestion_generator import QueryItemSuggestionGenerator

from metricflow_semantic_interfaces.references import MetricReference
from tests_metricflow_semantics.query.group_by_item.role.test_role_resolution import _resolver

_BLOCKED_CLASS = RoleEquivalenceClass.for_declared_role("blocked")


def _annotated_specs(
    lookup: SemanticManifestLookup, role_class: RoleEquivalenceClass, metric_name: str = "bookings"
) -> Mapping[str, AnnotatedSpec]:
    group_by_item_set = lookup.metric_lookup.get_common_group_by_items(
        metric_references=(MetricReference(metric_name),),
        set_filter=GroupByItemSetFilter.create(role_class=role_class),
    )
    return {annotated_spec.spec.dunder_name: annotated_spec for annotated_spec in group_by_item_set.annotated_specs}


def _resolve(lookup: SemanticManifestLookup, input_str: str, metric_name: str = "bookings") -> GroupByItemResolution:
    resolver, _ = _resolver(lookup, [metric_name])
    return resolver.resolve_matching_item_for_querying(
        spec_pattern=ObjectBuilderNamingScheme().spec_pattern(input_str, semantic_manifest_lookup=lookup),
        suggestion_generator=QueryItemSuggestionGenerator(
            input_naming_scheme=ObjectBuilderNamingScheme(),
            input_str=input_str,
            candidate_filters=QueryItemSuggestionGenerator.GROUP_BY_ITEM_CANDIDATE_FILTERS,
        ),
    )


def test_role_class_that_makes_the_join_invalid_does_not_get_the_item(  # noqa: D103
    sg_07_role_key_invalid_join_manifest_lookup: SemanticManifestLookup,
) -> None:
    lookup = sg_07_role_key_invalid_join_manifest_lookup

    assert "listing__review_text" in _annotated_specs(lookup, UNDECLARED_ROLE_CLASS)
    assert "listing__review_text" not in _annotated_specs(lookup, _BLOCKED_CLASS)
    assert "listing__country" in _annotated_specs(lookup, _BLOCKED_CLASS)


def test_items_of_other_models_are_not_affected_by_the_role_class(  # noqa: D103
    sg_07_role_key_invalid_join_manifest_lookup: SemanticManifestLookup,
) -> None:
    annotated_specs = _annotated_specs(sg_07_role_key_invalid_join_manifest_lookup, _BLOCKED_CLASS)

    assert "booking__booking_time__day" in annotated_specs


def test_resolution_accepts_a_role_that_keeps_the_join_valid(  # noqa: D103
    sg_07_role_key_invalid_join_manifest_lookup: SemanticManifestLookup,
) -> None:
    resolution = _resolve(sg_07_role_key_invalid_join_manifest_lookup, "Dimension('listing__review_text', role='fine')")

    assert resolution.spec is not None
    assert not resolution.issue_set.has_errors


def test_resolution_refuses_a_role_that_makes_the_join_invalid(  # noqa: D103
    sg_07_role_key_invalid_join_manifest_lookup: SemanticManifestLookup,
) -> None:
    resolution = _resolve(
        sg_07_role_key_invalid_join_manifest_lookup, "Dimension('listing__review_text', role='blocked')"
    )

    assert resolution.spec is None
    assert len(resolution.issue_set.issues) == 1
    issue = resolution.issue_set.issues[0]
    assert isinstance(issue, InvalidRoleIssue)
    assert issue.reason is InvalidRoleReason.JOIN_INVALID_IN_ROLE
    assert issue.role == "blocked"
    assert all("role='blocked'" in suggestion for suggestion in issue.suggestions)
    assert not any("review_text" in suggestion for suggestion in issue.suggestions)


def test_resolution_refuses_a_time_dimension_when_the_role_makes_the_join_invalid(  # noqa: D103
    sg_07_role_key_invalid_join_manifest_lookup: SemanticManifestLookup,
) -> None:
    resolution = _resolve(
        sg_07_role_key_invalid_join_manifest_lookup,
        "TimeDimension('listing__reviewed_at', 'day', role='blocked')",
    )

    assert resolution.spec is None
    issue = resolution.issue_set.issues[0]
    assert isinstance(issue, InvalidRoleIssue)
    assert issue.reason is InvalidRoleReason.JOIN_INVALID_IN_ROLE


def test_role_class_that_makes_the_local_entity_invalid_does_not_get_the_items(  # noqa: D103
    sg_07_role_key_invalid_join_manifest_lookup: SemanticManifestLookup,
) -> None:
    lookup = sg_07_role_key_invalid_join_manifest_lookup

    undeclared_specs = _annotated_specs(lookup, UNDECLARED_ROLE_CLASS, "reviews_recorded")
    blocked_specs = _annotated_specs(lookup, _BLOCKED_CLASS, "reviews_recorded")

    assert "listing__review_text" in undeclared_specs
    assert "listing__review_text" not in blocked_specs
    assert "review__review_text" in blocked_specs


def test_resolution_refuses_a_role_that_makes_the_local_entity_invalid(  # noqa: D103
    sg_07_role_key_invalid_join_manifest_lookup: SemanticManifestLookup,
) -> None:
    resolution = _resolve(
        sg_07_role_key_invalid_join_manifest_lookup,
        "Dimension('listing__review_text', role='blocked')",
        metric_name="reviews_recorded",
    )

    assert resolution.spec is None
    issue = resolution.issue_set.issues[0]
    assert isinstance(issue, InvalidRoleIssue)
    assert issue.reason is InvalidRoleReason.JOIN_INVALID_IN_ROLE


def test_join_after_another_join_is_checked_with_the_role_class(  # noqa: D103
    sg_07_role_key_invalid_join_manifest_lookup: SemanticManifestLookup,
) -> None:
    lookup = sg_07_role_key_invalid_join_manifest_lookup

    assert "listing__owner__owner_review_text" in _annotated_specs(lookup, UNDECLARED_ROLE_CLASS)
    assert "listing__owner__owner_review_text" not in _annotated_specs(lookup, _BLOCKED_CLASS)
    resolution = _resolve(lookup, "Dimension('owner__owner_review_text', entity_path=['listing'], role='blocked')")
    assert resolution.spec is None
    issue = resolution.issue_set.issues[0]
    assert isinstance(issue, InvalidRoleIssue)
    assert issue.reason is InvalidRoleReason.JOIN_INVALID_IN_ROLE


def test_role_only_binds_to_the_model_of_the_item_not_to_models_in_between(  # noqa: D103
    sg_07_role_key_invalid_join_manifest_lookup: SemanticManifestLookup,
) -> None:
    """The join to the reviews is invalid in the `blocked` role, but the role is bound to the reviewers."""
    lookup = sg_07_role_key_invalid_join_manifest_lookup

    assert "listing__reviewer__reviewer_name" in _annotated_specs(lookup, _BLOCKED_CLASS)
    resolution = _resolve(lookup, "Dimension('reviewer__reviewer_name', entity_path=['listing'], role='blocked')")
    assert resolution.spec is not None
    assert not resolution.issue_set.has_errors
