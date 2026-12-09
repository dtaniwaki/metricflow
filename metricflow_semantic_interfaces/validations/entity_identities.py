from __future__ import annotations

import logging
from collections import defaultdict
from typing import Dict, Generic, List, Sequence, Set

from metricflow_semantic_interfaces.protocols import Entity, SemanticManifestT, SemanticModel
from metricflow_semantic_interfaces.references import SemanticModelElementReference
from metricflow_semantic_interfaces.validations.validator_helpers import (
    FileContext,
    SemanticManifestValidationRule,
    SemanticModelElementContext,
    SemanticModelElementType,
    ValidationError,
    ValidationIssue,
    ValidationWarning,
    validate_safely,
)

logger = logging.getLogger(__name__)


def _entity_context(semantic_model: SemanticModel, entity: Entity) -> SemanticModelElementContext:
    return SemanticModelElementContext(
        file_context=FileContext.from_metadata(metadata=semantic_model.metadata),
        semantic_model_element=SemanticModelElementReference(
            semantic_model_name=semantic_model.name, element_name=entity.name
        ),
        element_type=SemanticModelElementType.ENTITY,
    )


class EntityIdentityNamespaceRule(SemanticManifestValidationRule[SemanticManifestT], Generic[SemanticManifestT]):
    """Checks that entity names and identities form one consistent namespace across the manifest.

    * One entity name maps to exactly one identity in every semantic model.
    * Every identity named by an `entity:` is the identity of an entity that is named after it somewhere.
    """

    @staticmethod
    @validate_safely(whats_being_done="checking that each entity name maps to one identity in the manifest")
    def validate_manifest(semantic_manifest: SemanticManifestT) -> Sequence[ValidationIssue]:  # noqa: D102
        identities_by_name: Dict[str, Set[str]] = defaultdict(set)
        identity_roots: Set[str] = set()
        for semantic_model in semantic_manifest.semantic_models:
            for entity in semantic_model.entities:
                identity = entity.identity
                identities_by_name[entity.name].add(identity)
                if identity == entity.name:
                    identity_roots.add(identity)

        issues: List[ValidationIssue] = []
        for semantic_model in semantic_manifest.semantic_models:
            for entity in semantic_model.entities:
                identities = identities_by_name[entity.name]
                if len(identities) > 1:
                    issues.append(
                        ValidationError(
                            context=_entity_context(semantic_model, entity),
                            message=(
                                f"Entity name `{entity.name}` maps to more than one identity across the manifest: "
                                f"{sorted(identities)}. An entity name must have the same identity in every "
                                f"semantic model."
                            ),
                        )
                    )
                if entity.entity is not None and entity.entity not in identity_roots:
                    issues.append(
                        ValidationError(
                            context=_entity_context(semantic_model, entity),
                            message=(
                                f"Entity `{entity.name}` in semantic model `{semantic_model.name}` has identity "
                                f"`{entity.entity}`, but no entity named `{entity.entity}` is declared without "
                                f"another identity."
                            ),
                        )
                    )
        return issues


class EntityRoleDeprecationRule(SemanticManifestValidationRule[SemanticManifestT], Generic[SemanticManifestT]):
    """Warns about the deprecated `role` field on entities."""

    @staticmethod
    @validate_safely(whats_being_done="checking for the deprecated entity role field")
    def validate_manifest(semantic_manifest: SemanticManifestT) -> Sequence[ValidationIssue]:  # noqa: D102
        issues: List[ValidationIssue] = []
        for semantic_model in semantic_manifest.semantic_models:
            for entity in semantic_model.entities:
                if entity.role is None:
                    continue
                issues.append(
                    ValidationWarning(
                        context=_entity_context(semantic_model, entity),
                        message=(
                            f"Entity `{entity.name}` in semantic model `{semantic_model.name}` sets `role`, which is "
                            f"deprecated and has no effect. Use `entity` to declare the entity's identity instead."
                        ),
                    )
                )
        return issues
