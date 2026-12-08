from __future__ import annotations

from metricflow_semantics.semantic_graph.lookups.join_lookup import SemanticModelJoinLookup
from metricflow_semantics.semantic_graph.lookups.manifest_object_lookup import ManifestObjectLookup
from metricflow_semantics.semantic_graph.model_id import SemanticModelId

from metricflow_semantic_interfaces.protocols import SemanticManifest


def test_join_descriptors_use_left_name_and_right_name(role_manifest: SemanticManifest) -> None:  # noqa: D103
    join_lookup = SemanticModelJoinLookup(ManifestObjectLookup(role_manifest))

    descriptors = join_lookup.get_join_model_on_right_descriptors(SemanticModelId.get_instance("bookings_source"))

    user_descriptors = descriptors[SemanticModelId.get_instance("users_source")]
    assert {(descriptor.entity_name, descriptor.right_entity_name) for descriptor in user_descriptors} == {
        ("guest", "user"),
        ("host", "user"),
    }
    listing_descriptors = descriptors[SemanticModelId.get_instance("listings_source")]
    assert {(descriptor.entity_name, descriptor.right_entity_name) for descriptor in listing_descriptors} == {
        ("listing", "listing")
    }
