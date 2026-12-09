from __future__ import annotations

import logging
from typing import Generic, List, Sequence, Set, Tuple

from metricflow_semantic_interfaces.naming.role import is_valid_role_value
from metricflow_semantic_interfaces.protocols import SemanticManifestT, SemanticModel
from metricflow_semantic_interfaces.references import SemanticModelReference
from metricflow_semantic_interfaces.type_enums import DimensionType, EntityType
from metricflow_semantic_interfaces.validations.validator_helpers import (
    FileContext,
    SemanticManifestValidationRule,
    SemanticModelContext,
    ValidationError,
    ValidationIssue,
    validate_safely,
)

logger = logging.getLogger(__name__)


class SemanticModelRoleKeyRule(SemanticManifestValidationRule[SemanticManifestT], Generic[SemanticManifestT]):
    """Checks that the role key of a semantic model is declared consistently with the model's elements.

    * The key dimension exists in the semantic model, is categorical, and is not part of a validity window.
    * Each entity of the key exists in the semantic model and is listed once.
    * No entity type of the key is natural.
    * The declared role values are lowercase letters and digits separated by single underscores, and are unique.
    * A role overridden for an entity is one of the declared role values, unless the values are dynamic.
    * Role values are lowercase letters and digits separated by single underscores, and a role value is overridden at most once per entity.
    """

    @staticmethod
    @validate_safely(whats_being_done="checking the role keys of semantic models")
    def validate_manifest(semantic_manifest: SemanticManifestT) -> Sequence[ValidationIssue]:  # noqa: D102
        issues: List[ValidationIssue] = []
        for semantic_model in semantic_manifest.semantic_models:
            issues.extend(SemanticModelRoleKeyRule._validate_semantic_model(semantic_model))
        return issues

    @staticmethod
    @validate_safely(whats_being_done="checking the role key of a semantic model")
    def _validate_semantic_model(semantic_model: SemanticModel) -> Sequence[ValidationIssue]:
        role_key = semantic_model.role_key
        if role_key is None:
            return []

        context = SemanticModelContext(
            file_context=FileContext.from_metadata(metadata=semantic_model.metadata),
            semantic_model=SemanticModelReference(semantic_model_name=semantic_model.name),
        )
        issues: List[ValidationIssue] = []

        def error(message: str) -> None:
            issues.append(ValidationError(context=context, message=message))

        key_dimension = next((dim for dim in semantic_model.dimensions if dim.name == role_key.dimension), None)
        if key_dimension is None:
            error(
                f"The role key dimension `{role_key.dimension}` of semantic model `{semantic_model.name}` is not a "
                f"dimension of that semantic model."
            )
        else:
            if key_dimension.type is not DimensionType.CATEGORICAL:
                error(
                    f"The role key dimension `{role_key.dimension}` of semantic model `{semantic_model.name}` must "
                    f"be categorical."
                )
            if key_dimension.validity_params is not None:
                error(
                    f"The role key dimension `{role_key.dimension}` of semantic model `{semantic_model.name}` cannot "
                    f"be part of a validity window."
                )

        declared_values: Set[str] = set()
        for value in role_key.allowed_values:
            if not is_valid_role_value(value):
                error(
                    f"The role value `{value}` of the role key of semantic model `{semantic_model.name}` must be "
                    f"lowercase letters and digits, optionally separated by single underscores (no `__`, no leading "
                    f"or trailing `_`)."
                )
            if value in declared_values:
                error(
                    f"The role value `{value}` of the role key of semantic model `{semantic_model.name}` is "
                    f"declared more than once."
                )
            declared_values.add(value)

        entity_names = {entity.name for entity in semantic_model.entities}
        seen_entities: Set[str] = set()
        for key_entity in role_key.entities:
            if key_entity.entity not in entity_names:
                error(
                    f"The role key of semantic model `{semantic_model.name}` lists entity `{key_entity.entity}`, "
                    f"which is not an entity of that semantic model."
                )
            if key_entity.entity in seen_entities:
                error(
                    f"The role key of semantic model `{semantic_model.name}` lists entity `{key_entity.entity}` "
                    f"more than once."
                )
            seen_entities.add(key_entity.entity)

            if key_entity.type is EntityType.NATURAL:
                error(
                    f"The role key type of entity `{key_entity.entity}` in semantic model `{semantic_model.name}` "
                    f"cannot be natural."
                )

            seen_roles: Set[Tuple[str, str]] = set()
            for role_type in key_entity.role_types:
                if role_type.type is EntityType.NATURAL:
                    error(
                        f"The type for role `{role_type.role}` of entity `{key_entity.entity}` in semantic model "
                        f"`{semantic_model.name}` cannot be natural."
                    )
                if not is_valid_role_value(role_type.role):
                    error(
                        f"The role `{role_type.role}` of entity `{key_entity.entity}` in semantic model "
                        f"`{semantic_model.name}` must be lowercase letters and digits, optionally separated by single "
                        f"underscores (no `__`, no leading or trailing `_`)."
                    )
                if (key_entity.entity, role_type.role) in seen_roles:
                    error(
                        f"The role `{role_type.role}` of entity `{key_entity.entity}` in semantic model "
                        f"`{semantic_model.name}` is declared more than once."
                    )
                if not role_key.allows(role_type.role):
                    error(
                        f"The role `{role_type.role}` of entity `{key_entity.entity}` in semantic model "
                        f"`{semantic_model.name}` is not one of the role values of the role key: "
                        f"{', '.join(role_key.allowed_values)}."
                    )
                seen_roles.add((key_entity.entity, role_type.role))

        return issues
