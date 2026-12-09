from __future__ import annotations

from metricflow_semantics.model.semantics.role_lookup import UNDECLARED_ROLE_CLASS, RoleEquivalenceClass, RoleLookup

from metricflow_semantic_interfaces.protocols import SemanticManifest
from metricflow_semantic_interfaces.type_enums import EntityType


def _role_lookup(manifest: SemanticManifest) -> RoleLookup:
    return RoleLookup(manifest.semantic_models)


def test_role_key_dimension(sg_06_role_key_manifest: SemanticManifest) -> None:  # noqa: D103
    role_lookup = _role_lookup(sg_06_role_key_manifest)

    assert role_lookup.role_key_dimension("listing_scores_source") == "score_kind"
    assert role_lookup.role_key_dimension("owner_scores_source") == "owner_score_kind"
    assert role_lookup.role_key_dimension("listings_source") is None
    assert set(role_lookup.model_names_with_role_key) == {"listing_scores_source", "owner_scores_source"}


def test_entity_type_in_role(sg_06_role_key_manifest: SemanticManifest) -> None:  # noqa: D103
    role_lookup = _role_lookup(sg_06_role_key_manifest)

    # The declared type is foreign.
    assert role_lookup.declared_entity_type("listing_scores_source", "listing") is EntityType.FOREIGN
    assert role_lookup.entity_type_in_role("listing_scores_source", "listing", "any_value") is EntityType.UNIQUE
    assert (
        role_lookup.entity_type_in_class("listing_scores_source", "listing", UNDECLARED_ROLE_CLASS) is EntityType.UNIQUE
    )
    # The override for one value takes precedence over the type for all other values.
    assert role_lookup.entity_type_in_role("listing_scores_source", "listing", "special") is EntityType.FOREIGN
    # Entities that the role key does not mention keep the declared type.
    assert role_lookup.entity_type_in_role("listing_scores_source", "score", "special") is EntityType.PRIMARY
    # Models without a role key keep the declared type.
    assert role_lookup.entity_type_in_role("listings_source", "owner", "special") is EntityType.FOREIGN


def test_equivalence_classes(sg_06_role_key_manifest: SemanticManifest) -> None:  # noqa: D103
    role_lookup = _role_lookup(sg_06_role_key_manifest)

    assert set(role_lookup.declared_roles) == {"special"}
    assert role_lookup.equivalence_classes == (
        RoleEquivalenceClass.for_declared_role("special"),
        UNDECLARED_ROLE_CLASS,
    )
    assert role_lookup.equivalence_class_of("special") == RoleEquivalenceClass.for_declared_role("special")
    assert role_lookup.equivalence_class_of("never_mentioned") == UNDECLARED_ROLE_CLASS
    assert len({role_lookup.equivalence_class_of(f"value_{i}") for i in range(100)}) == 1


def test_no_role_keys_have_one_equivalence_class(simple_semantic_manifest: SemanticManifest) -> None:  # noqa: D103
    role_lookup = _role_lookup(simple_semantic_manifest)

    assert role_lookup.model_names_with_role_key == ()
    assert role_lookup.equivalence_classes == (UNDECLARED_ROLE_CLASS,)
