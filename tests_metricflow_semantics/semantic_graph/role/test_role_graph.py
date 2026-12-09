from __future__ import annotations

from typing import Mapping, Optional, Sequence

import pytest
from metricflow_semantics.model.linkable_element_property import GroupByItemProperty
from metricflow_semantics.model.semantic_manifest_lookup import SemanticManifestLookup
from metricflow_semantics.model.semantics.element_filter import GroupByItemSetFilter
from metricflow_semantics.model.semantics.linkable_element_set_base import AnnotatedSpec
from metricflow_semantics.model.semantics.role_lookup import UNDECLARED_ROLE_CLASS, RoleEquivalenceClass
from metricflow_semantics.semantic_graph.builder.graph_builder import SemanticGraphBuilder
from metricflow_semantics.semantic_graph.edges.edge_labels import RoleClassLabel
from metricflow_semantics.semantic_graph.lookups.manifest_object_lookup import ManifestObjectLookup
from metricflow_semantics.semantic_graph.nodes.node_labels import (
    GroupByAttributeLabel,
    TimeDimensionLabel,
)
from metricflow_semantics.semantic_graph.sg_interfaces import SemanticGraph, SemanticGraphNode

from metricflow_semantic_interfaces.protocols import SemanticManifest
from metricflow_semantic_interfaces.references import MetricReference


def _annotated_specs_by_name(
    lookup: SemanticManifestLookup,
    metric_name: str,
    declared_role: Optional[str] = None,
    with_role_class: bool = False,
) -> Mapping[str, AnnotatedSpec]:
    role_class = None
    if with_role_class:
        role_class = (
            UNDECLARED_ROLE_CLASS if declared_role is None else RoleEquivalenceClass.for_declared_role(declared_role)
        )
    group_by_item_set = lookup.metric_lookup.get_common_group_by_items(
        metric_references=(MetricReference(metric_name),),
        set_filter=GroupByItemSetFilter.create(role_class=role_class),
    )
    return {annotated_spec.spec.dunder_name: annotated_spec for annotated_spec in group_by_item_set.annotated_specs}


def _role_joined_model_nodes(semantic_graph: SemanticGraph) -> Sequence[SemanticGraphNode]:
    return [node for node in semantic_graph.nodes if node.node_descriptor.node_name.startswith("RoleJoinedModel(")]


def test_dimension_and_time_dimension_are_roleable(sg_06_role_key_manifest_lookup: SemanticManifestLookup) -> None:
    """Items defined in a model with a role key carry the key dimension, and no other item does."""
    annotated_specs = _annotated_specs_by_name(sg_06_role_key_manifest_lookup, "scores_recorded")

    for dunder_name in ("score__score_value", "score__scored_at__day", "score__scored_at__month"):
        annotated_spec = annotated_specs[dunder_name]
        assert annotated_spec.role_key == "score_kind", dunder_name
        assert GroupByItemProperty.ROLEABLE in annotated_spec.property_set, dunder_name

    for dunder_name in ("score", "score__listing", "listing__owner"):
        annotated_spec = annotated_specs[dunder_name]
        assert annotated_spec.role_key is None, dunder_name
        assert GroupByItemProperty.ROLEABLE not in annotated_spec.property_set, dunder_name


def test_items_in_models_without_role_key_are_not_roleable(  # noqa: D103
    sg_06_role_key_manifest_lookup: SemanticManifestLookup,
) -> None:
    annotated_specs = _annotated_specs_by_name(sg_06_role_key_manifest_lookup, "bookings")

    assert annotated_specs["listing__country"].role_key is None
    assert annotated_specs["booking__booking_time__day"].role_key is None


def test_metric_time_is_never_roleable(sg_06_role_key_manifest_lookup: SemanticManifestLookup) -> None:  # noqa: D103
    for with_role_class in (False, True):
        annotated_specs = _annotated_specs_by_name(
            sg_06_role_key_manifest_lookup, "scores_recorded", with_role_class=with_role_class
        )
        metric_time_specs = [
            annotated_spec
            for dunder_name, annotated_spec in annotated_specs.items()
            if dunder_name.startswith("metric_time")
        ]
        assert len(metric_time_specs) > 0
        for annotated_spec in metric_time_specs:
            assert annotated_spec.role_key is None
            assert GroupByItemProperty.ROLEABLE not in annotated_spec.property_set


def test_role_only_join_is_denied_without_role(sg_06_role_key_manifest_lookup: SemanticManifestLookup) -> None:
    """The scores can't be joined to bookings without a role as the listing entity is foreign on both sides."""
    annotated_specs = _annotated_specs_by_name(sg_06_role_key_manifest_lookup, "bookings")

    assert "listing__score_value" not in annotated_specs
    assert "listing__scored_at__day" not in annotated_specs
    assert not any(
        GroupByItemProperty.ROLE_ONLY in annotated_spec.property_set for annotated_spec in annotated_specs.values()
    )


def test_role_only_join_is_allowed_with_role(  # noqa: D103
    sg_06_role_key_manifest_lookup: SemanticManifestLookup,
) -> None:
    annotated_specs = _annotated_specs_by_name(sg_06_role_key_manifest_lookup, "bookings", with_role_class=True)

    for dunder_name in ("listing__score_value", "listing__scored_at__day"):
        annotated_spec = annotated_specs[dunder_name]
        assert GroupByItemProperty.ROLE_ONLY in annotated_spec.property_set, dunder_name
        assert GroupByItemProperty.ROLEABLE in annotated_spec.property_set, dunder_name
        assert annotated_spec.role_key == "score_kind", dunder_name

    key_dimension_spec = annotated_specs["listing__score_kind"]
    assert GroupByItemProperty.ROLE_ONLY in key_dimension_spec.property_set
    assert annotated_specs["listing__score_value"].origin_semantic_model_names == ("listing_scores_source",)

    # Items that do not need a role are in the set, but are not marked as needing one.
    assert GroupByItemProperty.ROLE_ONLY not in annotated_specs["listing__country"].property_set


def test_role_key_dimension_is_not_roleable(sg_06_role_key_manifest_lookup: SemanticManifestLookup) -> None:
    """A roled key dimension would always equal the role."""
    for with_role_class in (False, True):
        annotated_specs = _annotated_specs_by_name(
            sg_06_role_key_manifest_lookup, "scores_recorded", with_role_class=with_role_class
        )
        key_dimension_spec = annotated_specs["score__score_kind"]
        assert key_dimension_spec.role_key is None
        assert GroupByItemProperty.ROLEABLE not in key_dimension_spec.property_set


def test_role_only_join_ends_at_the_model(sg_06_role_key_manifest: SemanticManifest) -> None:
    """Nothing can be joined after the model that is joined using the role's entity types."""
    semantic_graph = SemanticGraphBuilder(ManifestObjectLookup(sg_06_role_key_manifest)).build()
    role_joined_model_nodes = _role_joined_model_nodes(semantic_graph)

    assert {node.node_descriptor.node_name for node in role_joined_model_nodes} == {
        "RoleJoinedModel(listing_scores_source)",
        "RoleJoinedModel(owner_scores_source)",
    }
    for role_joined_model_node in role_joined_model_nodes:
        successors = semantic_graph.successors(role_joined_model_node)
        assert len(successors) > 0
        for successor in successors:
            assert (
                GroupByAttributeLabel.get_instance() in successor.labels
                or TimeDimensionLabel.get_instance() in successor.labels
            ), successor


def test_only_role_only_edges_lead_to_the_role_joined_model_node(  # noqa: D103
    sg_06_role_key_manifest: SemanticManifest,
) -> None:
    semantic_graph = SemanticGraphBuilder(ManifestObjectLookup(sg_06_role_key_manifest)).build()

    for role_joined_model_node in _role_joined_model_nodes(semantic_graph):
        incoming_edges = semantic_graph.edges_with_head_node(role_joined_model_node)
        assert len(incoming_edges) > 0
        for edge in incoming_edges:
            assert (
                RoleClassLabel.get_instance(UNDECLARED_ROLE_CLASS) in edge.labels
                or RoleClassLabel.get_instance(RoleEquivalenceClass.for_declared_role("special")) in edge.labels
            )


def test_role_only_join_after_another_join(sg_06_role_key_manifest_lookup: SemanticManifestLookup) -> None:
    """The role-only join can be the last hop of a multi-hop path."""
    unroled = _annotated_specs_by_name(sg_06_role_key_manifest_lookup, "bookings")
    roled = _annotated_specs_by_name(sg_06_role_key_manifest_lookup, "bookings", with_role_class=True)

    assert "listing__owner__owner_rating" not in unroled
    annotated_spec = roled["listing__owner__owner_rating"]
    assert annotated_spec.role_key == "owner_score_kind"
    assert GroupByItemProperty.MULTI_HOP in annotated_spec.property_set
    assert GroupByItemProperty.ROLE_ONLY in annotated_spec.property_set


def test_role_only_item_in_local_model(sg_06_role_key_manifest_lookup: SemanticManifestLookup) -> None:
    """A model can be queried by an entity that is only valid on the right side of a join inside a role."""
    unroled = _annotated_specs_by_name(sg_06_role_key_manifest_lookup, "scores_recorded")
    roled = _annotated_specs_by_name(sg_06_role_key_manifest_lookup, "scores_recorded", with_role_class=True)

    assert "listing__score_value" not in unroled
    assert GroupByItemProperty.ROLE_ONLY in roled["listing__score_value"].property_set
    assert GroupByItemProperty.ROLE_ONLY not in roled["score__score_value"].property_set


@pytest.mark.parametrize(
    ("declared_role", "expect_join"),
    (
        (None, True),
        ("special", False),
    ),
)
def test_equivalence_class_changes_the_available_items(  # noqa: D103
    sg_06_role_key_manifest_lookup: SemanticManifestLookup, declared_role: Optional[str], expect_join: bool
) -> None:
    annotated_specs = _annotated_specs_by_name(
        sg_06_role_key_manifest_lookup, "bookings", declared_role=declared_role, with_role_class=True
    )

    assert ("listing__score_value" in annotated_specs) is expect_join
    # Another model's role key does not mention the declared role, so its join is the same in every class.
    assert "listing__owner__owner_rating" in annotated_specs
