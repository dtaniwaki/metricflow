from __future__ import annotations

import logging
from collections.abc import Mapping
from functools import cached_property
from typing import Iterable, Optional

from metricflow_semantics.toolkit.collections.ordered_set import FrozenOrderedSet
from metricflow_semantics.toolkit.dataclass_helpers import fast_frozen_dataclass
from metricflow_semantics.toolkit.mf_type_aliases import AnyLengthTuple

from metricflow_semantic_interfaces.protocols import SemanticModel
from metricflow_semantic_interfaces.protocols.role_key import RoleKey
from metricflow_semantic_interfaces.type_enums import EntityType

logger = logging.getLogger(__name__)


@fast_frozen_dataclass()
class RoleEquivalenceClass:
    """A set of role values that make every semantic model behave the same way.

    Entity types in a role can be overridden for individual role values. All values without an override are
    interchangeable and form the undeclared class.
    """

    _declared_role: Optional[str]

    @staticmethod
    def for_declared_role(role: str) -> RoleEquivalenceClass:
        """The class of a role value that a semantic model overrides an entity type for."""
        return RoleEquivalenceClass(_declared_role=role)

    @property
    def is_undeclared(self) -> bool:
        """True for the class of the values that no semantic model declares an override for."""
        return self._declared_role is None

    @property
    def declared_role(self) -> str:
        """The role value of a declared class."""
        if self._declared_role is None:
            raise ValueError("The undeclared class does not stand for a single role value.")
        return self._declared_role

    @property
    def display_name(self) -> str:  # noqa: D102
        return "<undeclared>" if self._declared_role is None else self._declared_role

    @property
    def sort_key(self) -> tuple[bool, str]:
        """Declared classes sort by role value, followed by the undeclared class."""
        return (self._declared_role is None, self._declared_role or "")


UNDECLARED_ROLE_CLASS = RoleEquivalenceClass(_declared_role=None)


class RoleLookup:
    """Answers questions about the role keys that are declared in semantic models."""

    def __init__(self, semantic_models: Iterable[SemanticModel]) -> None:  # noqa: D107
        self._model_name_to_role_key: dict[str, RoleKey] = {}
        self._model_name_to_entity_name_to_declared_type: dict[str, dict[str, EntityType]] = {}
        for semantic_model in semantic_models:
            self._model_name_to_entity_name_to_declared_type[semantic_model.name] = {
                entity.name: entity.type for entity in semantic_model.entities
            }
            role_key = semantic_model.role_key
            if role_key is not None:
                self._model_name_to_role_key[semantic_model.name] = role_key

    @cached_property
    def model_names_with_role_key(self) -> AnyLengthTuple[str]:  # noqa: D102
        return tuple(self._model_name_to_role_key)

    def has_role_key(self, model_name: str) -> bool:  # noqa: D102
        return model_name in self._model_name_to_role_key

    def role_key_dimension(self, model_name: str) -> Optional[str]:
        """Return the name of the dimension that selects the role of the model, if the model has a role key."""
        role_key = self._model_name_to_role_key.get(model_name)
        return role_key.dimension if role_key is not None else None

    def role_key_for_dimension(self, model_name: str, dimension_name: str) -> Optional[RoleKey]:
        """Return the role key of the model if the dimension is the one that selects the role."""
        role_key = self._model_name_to_role_key.get(model_name)
        if role_key is None or role_key.dimension != dimension_name:
            return None
        return role_key

    def declared_entity_type(self, model_name: str, entity_name: str) -> EntityType:
        """Return the type of the entity when no role is bound to the semantic model."""
        return self._model_name_to_entity_name_to_declared_type[model_name][entity_name]

    def entity_type_in_role(self, model_name: str, entity_name: str, role: str) -> EntityType:
        """Return the type of the entity while the model is filtered to the role value."""
        return self.entity_type_in_class(model_name, entity_name, self.equivalence_class_of(role))

    def entity_type_in_class(self, model_name: str, entity_name: str, role_class: RoleEquivalenceClass) -> EntityType:
        """Return the type of the entity while the model is filtered to a role value in the class."""
        declared_type = self.declared_entity_type(model_name, entity_name)
        role_key = self._model_name_to_role_key.get(model_name)
        if role_key is None:
            return declared_type
        for role_key_entity in role_key.entities:
            if role_key_entity.entity != entity_name:
                continue
            if not role_class.is_undeclared:
                for role_type_override in role_key_entity.role_types:
                    if role_type_override.role == role_class.declared_role:
                        return role_type_override.type
            if role_key_entity.type is not None:
                return role_key_entity.type
            return declared_type
        return declared_type

    @cached_property
    def declared_roles(self) -> FrozenOrderedSet[str]:
        """The role values that at least one semantic model overrides an entity type for."""
        return FrozenOrderedSet(
            sorted(
                {
                    role_type_override.role
                    for role_key in self._model_name_to_role_key.values()
                    for role_key_entity in role_key.entities
                    for role_type_override in role_key_entity.role_types
                }
            )
        )

    @cached_property
    def equivalence_classes(self) -> AnyLengthTuple[RoleEquivalenceClass]:
        """One class for each declared role value, and one for every other value."""
        return tuple(self._role_to_equivalence_class.values()) + (UNDECLARED_ROLE_CLASS,)

    @cached_property
    def _role_to_equivalence_class(self) -> Mapping[str, RoleEquivalenceClass]:
        return {role: RoleEquivalenceClass.for_declared_role(role) for role in self.declared_roles}

    def equivalence_class_of(self, role: str) -> RoleEquivalenceClass:
        """Return the class of the role value. Values that no semantic model mentions are valid."""
        return self._role_to_equivalence_class.get(role, UNDECLARED_ROLE_CLASS)
