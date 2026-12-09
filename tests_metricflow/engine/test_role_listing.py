from __future__ import annotations

from typing import Optional

import pytest

from metricflow.engine.models import Entity
from metricflow_semantic_interfaces.implementations.elements.entity import PydanticEntity
from metricflow_semantic_interfaces.references import SemanticModelReference
from metricflow_semantic_interfaces.type_enums import EntityType


@pytest.mark.parametrize(("identity_name", "expected_identity"), ((None, "guest"), ("user", "user")))
def test_entity_exposes_identity(identity_name: Optional[str], expected_identity: str) -> None:  # noqa: D103
    pydantic_entity = PydanticEntity(
        name="guest",
        description=None,
        type=EntityType.FOREIGN,
        role=None,
        entity=identity_name,
        config=None,
    )

    entity = Entity.from_pydantic(pydantic_entity, SemanticModelReference("bookings_source"))

    assert entity.identity == expected_identity
