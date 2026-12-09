from __future__ import annotations

import logging
from typing import Optional, Sequence

from typing_extensions import override

from metricflow_semantic_interfaces.implementations.base import HashableBaseModel
from metricflow_semantic_interfaces.protocols import ProtocolHint
from metricflow_semantic_interfaces.protocols.role_key import RoleKey, RoleKeyEntity, RoleTypeOverride
from metricflow_semantic_interfaces.type_enums import EntityType
from msi_pydantic_shim import Field

logger = logging.getLogger(__name__)


class PydanticRoleTypeOverride(HashableBaseModel, ProtocolHint[RoleTypeOverride]):  # noqa: D101
    @override
    def _implements_protocol(self) -> RoleTypeOverride:  # noqa: D102
        return self

    role: str
    type: EntityType


class PydanticRoleKeyEntity(HashableBaseModel, ProtocolHint[RoleKeyEntity]):  # noqa: D101
    @override
    def _implements_protocol(self) -> RoleKeyEntity:  # noqa: D102
        return self

    entity: str
    # The entity type to use inside a role. None keeps the declared type.
    type: Optional[EntityType] = None
    # Per-role overrides of `type`.
    role_types: Sequence[PydanticRoleTypeOverride] = Field(default_factory=list)


class PydanticRoleKey(HashableBaseModel, ProtocolHint[RoleKey]):  # noqa: D101
    @override
    def _implements_protocol(self) -> RoleKey:  # noqa: D102
        return self

    dimension: str
    entities: Sequence[PydanticRoleKeyEntity] = Field(default_factory=list)
