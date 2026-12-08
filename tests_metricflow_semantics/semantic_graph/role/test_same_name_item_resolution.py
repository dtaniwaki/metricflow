from __future__ import annotations

from typing import Mapping

from metricflow_semantics.model.linkable_element_property import GroupByItemProperty
from metricflow_semantics.model.semantic_manifest_lookup import SemanticManifestLookup
from metricflow_semantics.model.semantics.element_filter import GroupByItemSetFilter
from metricflow_semantics.model.semantics.linkable_element_set_base import AnnotatedSpec
from metricflow_semantics.model.semantics.role_lookup import RoleEquivalenceClass

from metricflow_semantic_interfaces.protocols import SemanticManifest
from metricflow_semantic_interfaces.references import MetricReference

_SAME_NAME = "listing__grade"


def _annotated_specs_by_name(
    manifest: SemanticManifest, set_filter: GroupByItemSetFilter
) -> Mapping[str, AnnotatedSpec]:
    group_by_item_set = SemanticManifestLookup(manifest).metric_lookup.get_common_group_by_items(
        metric_references=(MetricReference("bookings"),),
        set_filter=set_filter,
    )
    return {annotated_spec.spec.dunder_name: annotated_spec for annotated_spec in group_by_item_set.annotated_specs}


def test_unroled_resolution_uses_the_model_that_needs_no_role(role_manifest: SemanticManifest) -> None:
    """`listing__grade` is also in a model that is only joinable inside a role, which must not compete."""
    annotated_spec = _annotated_specs_by_name(role_manifest, GroupByItemSetFilter.create())[_SAME_NAME]

    assert annotated_spec.origin_semantic_model_names == ("listing_grades_source",)
    assert annotated_spec.role_key is None
    assert GroupByItemProperty.ROLE_ONLY not in annotated_spec.property_set


def test_roled_resolution_uses_the_model_that_declares_the_role_key(role_manifest: SemanticManifest) -> None:
    """The unroled model with the same name must not make the roled item ambiguous."""
    annotated_spec = _annotated_specs_by_name(
        role_manifest,
        GroupByItemSetFilter.create(role_class=RoleEquivalenceClass(declared_role=None), roleable_only=True),
    )[_SAME_NAME]

    assert annotated_spec.origin_semantic_model_names == ("listing_scores_source",)
    assert annotated_spec.role_key == "score_kind"
    assert GroupByItemProperty.ROLE_ONLY in annotated_spec.property_set
    assert GroupByItemProperty.ROLEABLE in annotated_spec.property_set


def test_roleable_only_excludes_the_role_key_dimension(role_manifest: SemanticManifest) -> None:  # noqa: D103
    annotated_specs = _annotated_specs_by_name(
        role_manifest,
        GroupByItemSetFilter.create(role_class=RoleEquivalenceClass(declared_role=None), roleable_only=True),
    )

    assert "listing__score_kind" not in annotated_specs
    assert all(
        GroupByItemProperty.ROLEABLE in annotated_spec.property_set for annotated_spec in annotated_specs.values()
    )
