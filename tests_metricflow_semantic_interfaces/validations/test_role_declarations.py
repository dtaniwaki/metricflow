from __future__ import annotations

import logging
import textwrap
from typing import Sequence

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


def _manifest(*yaml_documents: str) -> PydanticSemanticManifest:
    files = [
        YamlConfigFile(filepath=f"file_{index}.yaml", contents=contents)
        for index, contents in enumerate([_USERS_YAML, *yaml_documents])
    ]
    return parse_yaml_files_to_validation_ready_semantic_manifest(
        [EXAMPLE_PROJECT_CONFIGURATION_YAML_CONFIG_FILE, *files]
    ).semantic_manifest


def _validate(manifest: PydanticSemanticManifest, rule: SemanticManifestValidationRule) -> None:  # type: ignore[type-arg]
    SemanticManifestValidator[PydanticSemanticManifest]([rule]).checked_validations(manifest)


def test_manifest_without_identities_valid() -> None:  # noqa: D103
    _validate(_manifest(), EntityIdentityNamespaceRule[PydanticSemanticManifest]())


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
