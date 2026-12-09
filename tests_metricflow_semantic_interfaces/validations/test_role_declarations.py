from __future__ import annotations

import logging
import textwrap
from typing import Optional, Sequence

import pytest

from metricflow_semantic_interfaces.implementations.semantic_manifest import PydanticSemanticManifest
from metricflow_semantic_interfaces.parsing.dir_to_model import (
    parse_yaml_files_to_validation_ready_semantic_manifest,
)
from metricflow_semantic_interfaces.parsing.objects import YamlConfigFile
from metricflow_semantic_interfaces.validations.entity_identities import (
    EntityIdentityNamespaceRule,
    EntityRoleDeprecationRule,
)
from metricflow_semantic_interfaces.validations.role_keys import SemanticModelRoleKeyRule
from metricflow_semantic_interfaces.validations.semantic_manifest_validator import SemanticManifestValidator
from metricflow_semantic_interfaces.validations.validator_helpers import (
    SemanticManifestValidationException,
    SemanticManifestValidationRule,
)
from tests_metricflow_semantic_interfaces.example_project_configuration import (
    EXAMPLE_PROJECT_CONFIGURATION_YAML_CONFIG_FILE,
)

logger = logging.getLogger(__name__)

_USERS_YAML = textwrap.dedent(
    """\
    semantic_model:
      name: users
      node_relation:
        schema_name: some_schema
        alias: users
      entities:
        - name: user
          type: primary
      dimensions:
        - name: home_state
          type: categorical
    """
)

_BOOKINGS_YAML = textwrap.dedent(
    """\
    semantic_model:
      name: bookings
      node_relation:
        schema_name: some_schema
        alias: bookings
      entities:
        - name: booking
          type: primary
        - name: guest
          entity: user
          type: foreign
          expr: guest_user_id
        - name: host
          entity: user
          type: foreign
          expr: host_user_id
    """
)

_LISTING_SCORES_YAML = textwrap.dedent(
    """\
    semantic_model:
      name: listing_scores
      node_relation:
        schema_name: some_schema
        alias: listing_scores
      entities:
        - name: score
          type: primary
        - name: subject
          entity: user
          type: foreign
        - name: listing
          type: foreign
      dimensions:
        - name: score_kind
          type: categorical
        - name: grade
          type: categorical
        - name: scored_at
          type: time
          type_params:
            time_granularity: day
        - name: valid_from
          type: time
          type_params:
            time_granularity: day
            validity_params:
              is_start: true
        - name: valid_to
          type: time
          type_params:
            time_granularity: day
            validity_params:
              is_end: true
    """
)

_LISTINGS_YAML = textwrap.dedent(
    """\
    semantic_model:
      name: listings
      node_relation:
        schema_name: some_schema
        alias: listings
      entities:
        - name: listing
          type: primary
    """
)


def _manifest(*yaml_documents: str, role_key_yaml: Optional[str] = None) -> PydanticSemanticManifest:
    listing_scores_yaml = _LISTING_SCORES_YAML
    if role_key_yaml is not None:
        listing_scores_yaml += textwrap.indent(textwrap.dedent(role_key_yaml), "  ")
    files = [
        YamlConfigFile(filepath=f"file_{index}.yaml", contents=contents)
        for index, contents in enumerate([listing_scores_yaml, _LISTINGS_YAML, _USERS_YAML, *yaml_documents])
    ]
    return parse_yaml_files_to_validation_ready_semantic_manifest(
        [EXAMPLE_PROJECT_CONFIGURATION_YAML_CONFIG_FILE, *files]
    ).semantic_manifest


def _role_key_manifest(role_key_yaml: str) -> PydanticSemanticManifest:
    return _manifest(_BOOKINGS_YAML, role_key_yaml=role_key_yaml)


def _validate(manifest: PydanticSemanticManifest, rule: SemanticManifestValidationRule) -> None:  # type: ignore[type-arg]
    SemanticManifestValidator[PydanticSemanticManifest]([rule]).checked_validations(manifest)


def _validate_role_key(role_key_yaml: str) -> None:
    _validate(_role_key_manifest(role_key_yaml), SemanticModelRoleKeyRule[PydanticSemanticManifest]())


def test_role_key_valid() -> None:  # noqa: D103
    _validate_role_key(
        """\
        role_key:
          dimension: score_kind
          values: dynamic
          entities:
            - entity: subject
              type: unique
              role_types:
                - {role: location, type: primary}
                - {role: cleanliness_2, type: unique}
            - entity: listing
        """
    )


def test_manifest_without_declarations_valid() -> None:  # noqa: D103
    manifest = _manifest()
    _validate(manifest, SemanticModelRoleKeyRule[PydanticSemanticManifest]())
    _validate(manifest, EntityIdentityNamespaceRule[PydanticSemanticManifest]())


@pytest.mark.parametrize("role", ["a__b", "_a", "a_", "A", "", "a\n"])
def test_role_key_invalid_role_values(role: str) -> None:  # noqa: D103
    manifest = _role_key_manifest(
        """\
        role_key:
          dimension: score_kind
          values: dynamic
          entities:
            - entity: subject
              role_types:
                - {role: placeholder, type: primary}
        """
    )
    role_key = manifest.semantic_models[0].role_key
    assert role_key is not None
    role_key.entities[0].role_types[0].role = role
    with pytest.raises(SemanticManifestValidationException, match="must be lowercase letters and digits"):
        _validate(manifest, SemanticModelRoleKeyRule[PydanticSemanticManifest]())


@pytest.mark.parametrize("role", ["cleanliness", "role_3", "3"])
def test_role_key_valid_role_values(role: str) -> None:  # noqa: D103
    _validate_role_key(
        f"""\
        role_key:
          dimension: score_kind
          values: dynamic
          entities:
            - entity: subject
              role_types:
                - {{role: "{role}", type: primary}}
        """
    )


@pytest.mark.parametrize(
    ("role_key_yaml", "error_pattern"),
    [
        (
            """\
            role_key:
              dimension: missing_dimension
              values: dynamic
            """,
            "The role key dimension `missing_dimension` of semantic model `listing_scores` is not a dimension",
        ),
        (
            """\
            role_key:
              dimension: scored_at
              values: dynamic
            """,
            "The role key dimension `scored_at` of semantic model `listing_scores` must be categorical",
        ),
        (
            """\
            role_key:
              dimension: valid_from
              values: dynamic
            """,
            "The role key dimension `valid_from` of semantic model `listing_scores` must be categorical",
        ),
        (
            """\
            role_key:
              dimension: score_kind
              values: dynamic
              entities:
                - entity: missing_entity
            """,
            "lists entity `missing_entity`, which is not an entity of that semantic model",
        ),
        (
            """\
            role_key:
              dimension: score_kind
              values: dynamic
              entities:
                - entity: subject
                - entity: subject
            """,
            "lists entity `subject` more than once",
        ),
        (
            """\
            role_key:
              dimension: score_kind
              values: dynamic
              entities:
                - entity: subject
                  type: natural
            """,
            "role key type of entity `subject` in semantic model `listing_scores` cannot be natural",
        ),
        (
            """\
            role_key:
              dimension: score_kind
              values: dynamic
              entities:
                - entity: subject
                  role_types:
                    - {role: location, type: natural}
            """,
            "The type for role `location` of entity `subject` in semantic model `listing_scores` cannot be natural",
        ),
        (
            """\
            role_key:
              dimension: score_kind
              values: dynamic
              entities:
                - entity: subject
                  role_types:
                    - {role: location, type: primary}
                    - {role: location, type: unique}
            """,
            "The role `location` of entity `subject` in semantic model `listing_scores` is declared more than once",
        ),
    ],
)
def test_role_key_violations(role_key_yaml: str, error_pattern: str) -> None:  # noqa: D103
    with pytest.raises(SemanticManifestValidationException, match=error_pattern):
        _validate_role_key(role_key_yaml)


def test_role_key_validity_window_dimension_rejected() -> None:  # noqa: D103
    manifest = _role_key_manifest(
        """\
        role_key:
          dimension: valid_from
          values: dynamic
        """
    )
    results = SemanticManifestValidator[PydanticSemanticManifest](
        [SemanticModelRoleKeyRule[PydanticSemanticManifest]()]
    ).validate_semantic_manifest(manifest)
    messages = [issue.message for issue in results.errors]
    assert any("cannot be part of a validity window" in message for message in messages)


def test_same_role_for_different_entities_valid() -> None:  # noqa: D103
    _validate_role_key(
        """\
        role_key:
          dimension: score_kind
          values: dynamic
          entities:
            - entity: subject
              role_types:
                - {role: location, type: primary}
            - entity: listing
              role_types:
                - {role: location, type: primary}
        """
    )


def test_entity_identity_valid() -> None:  # noqa: D103
    _validate(_manifest(_BOOKINGS_YAML), EntityIdentityNamespaceRule[PydanticSemanticManifest]())


def test_entity_name_with_two_identities_rejected() -> None:  # noqa: D103
    other_model_yaml = textwrap.dedent(
        """\
        semantic_model:
          name: reviews
          node_relation:
            schema_name: some_schema
            alias: reviews
          entities:
            - name: review
              type: primary
            - name: guest
              type: foreign
        """
    )
    with pytest.raises(
        SemanticManifestValidationException,
        match=r"Entity name `guest` maps to more than one identity across the manifest: \['guest', 'user'\]",
    ):
        _validate(_manifest(_BOOKINGS_YAML, other_model_yaml), EntityIdentityNamespaceRule[PydanticSemanticManifest]())


def test_entity_identity_without_matching_entity_rejected() -> None:  # noqa: D103
    bookings_yaml = _BOOKINGS_YAML.replace("entity: user", "entity: account")
    with pytest.raises(
        SemanticManifestValidationException,
        match="Entity `guest` in semantic model `bookings` has identity `account`, but no entity named `account`",
    ):
        _validate(_manifest(bookings_yaml), EntityIdentityNamespaceRule[PydanticSemanticManifest]())


def test_entity_identity_pointing_at_another_alias_rejected() -> None:  # noqa: D103
    bookings_yaml = _BOOKINGS_YAML.replace("entity: user", "entity: host", 1)
    with pytest.raises(SemanticManifestValidationException, match="has identity `host`"):
        _validate(_manifest(bookings_yaml), EntityIdentityNamespaceRule[PydanticSemanticManifest]())


def _warnings(manifest: PydanticSemanticManifest, rule: SemanticManifestValidationRule) -> Sequence[str]:  # type: ignore[type-arg]
    results = SemanticManifestValidator[PydanticSemanticManifest]([rule]).validate_semantic_manifest(manifest)
    assert not results.has_blocking_issues
    return [issue.message for issue in results.warnings]


def test_entity_role_emits_deprecation_warning() -> None:  # noqa: D103
    bookings_yaml = _BOOKINGS_YAML.replace("- name: booking\n", "- name: booking\n      role: legacy_role\n")
    warnings = _warnings(_manifest(bookings_yaml), EntityRoleDeprecationRule[PydanticSemanticManifest]())
    assert len(warnings) == 1
    assert "Entity `booking` in semantic model `bookings` sets `role`, which is deprecated" in warnings[0]
    assert "Use `entity`" in warnings[0]


def test_entity_without_role_emits_no_warning() -> None:  # noqa: D103
    assert _warnings(_manifest(_BOOKINGS_YAML), EntityRoleDeprecationRule[PydanticSemanticManifest]()) == []


def test_deprecated_role_still_parses() -> None:  # noqa: D103
    bookings_yaml = _BOOKINGS_YAML.replace("- name: booking\n", "- name: booking\n      role: legacy_role\n")
    manifest = _manifest(bookings_yaml)
    bookings = next(model for model in manifest.semantic_models if model.name == "bookings")
    assert bookings.entities[0].role == "legacy_role"


def _role_key_with_values(values: str, role_types: str = "") -> str:
    return (
        textwrap.dedent(
            f"""\
        role_key:
          dimension: score_kind
          values: {values}
          entities:
            - entity: subject
        """
        )
        + textwrap.indent(textwrap.dedent(role_types), "      ")
    )


def test_role_key_declared_values_valid() -> None:  # noqa: D103
    _validate_role_key(
        _role_key_with_values(
            "[cleanliness, location]",
            """\
            role_types:
              - {role: location, type: primary}
            """,
        )
    )


def test_role_key_duplicate_values_rejected() -> None:  # noqa: D103
    with pytest.raises(SemanticManifestValidationException, match="role value `location`.*declared more than once"):
        _validate_role_key(_role_key_with_values("[cleanliness, location, location]"))


def test_role_key_invalid_declared_value_rejected() -> None:  # noqa: D103
    manifest = _role_key_manifest(_role_key_with_values("[cleanliness]"))
    role_key = manifest.semantic_models[0].role_key
    assert role_key is not None
    role_key.values = ["clean__liness"]
    with pytest.raises(SemanticManifestValidationException, match="role value `clean__liness`.*must be lowercase"):
        _validate(manifest, SemanticModelRoleKeyRule[PydanticSemanticManifest]())


def test_role_key_role_type_outside_declared_values_rejected() -> None:  # noqa: D103
    with pytest.raises(SemanticManifestValidationException, match="role `comfort`.*not one of the role values"):
        _validate_role_key(
            _role_key_with_values(
                "[cleanliness, location]",
                """\
                role_types:
                  - {role: comfort, type: primary}
                """,
            )
        )


def test_role_key_role_type_with_dynamic_values_valid() -> None:  # noqa: D103
    _validate_role_key(
        _role_key_with_values(
            "dynamic",
            """\
            role_types:
              - {role: comfort, type: primary}
            """,
        )
    )
