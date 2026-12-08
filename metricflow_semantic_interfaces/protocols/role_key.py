from __future__ import annotations

from abc import abstractmethod
from typing import Optional, Protocol, Sequence

from metricflow_semantic_interfaces.type_enums import EntityType


class RoleTypeOverride(Protocol):
    """The entity type to use for one role value, in place of the entity's default role type."""

    @property
    @abstractmethod
    def role(self) -> str:
        """The role value this override applies to. Lowercase letters and digits separated by single underscores."""
        pass

    @property
    @abstractmethod
    def type(self) -> EntityType:  # noqa: D102
        pass


class RoleKeyEntity(Protocol):
    """How one entity of a semantic model behaves when the semantic model is filtered to a role value."""

    @property
    @abstractmethod
    def entity(self) -> str:
        """The name of an entity of the semantic model that declares the role key."""
        pass

    @property
    @abstractmethod
    def type(self) -> Optional[EntityType]:
        """The entity type to use for every role value without an override. None keeps the declared type."""
        pass

    @property
    @abstractmethod
    def role_types(self) -> Sequence[RoleTypeOverride]:
        """Entity types for individual role values."""
        pass


class RoleKey(Protocol):
    """The categorical dimension whose values select one role of a semantic model.

    A semantic model with a role key can be used once per value of the key dimension, and within each use only the
    rows with that value are visible.
    """

    @property
    @abstractmethod
    def dimension(self) -> str:
        """The name of a categorical dimension of the semantic model."""
        pass

    @property
    @abstractmethod
    def entities(self) -> Sequence[RoleKeyEntity]:  # noqa: D102
        pass
