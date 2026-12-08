from __future__ import annotations

from typing import Optional

import pytest
from dbt_metricflow.cli.main import _role_annotation
from metricflow_semantic_interfaces.references import SemanticModelReference
from metricflow_semantic_interfaces.type_enums import DimensionType

from metricflow.engine.models import Dimension


@pytest.mark.parametrize(
    ("role_key", "requires_role", "expected"),
    (
        (None, False, ""),
        ("score_kind", False, " (roleable by score_kind)"),
        ("score_kind", True, " (roleable by score_kind, role required)"),
    ),
)
def test_role_annotation(role_key: Optional[str], requires_role: bool, expected: str) -> None:  # noqa: D103
    dimension = Dimension(
        name="score_value",
        dunder_name="listing__score_value",
        description=None,
        type=DimensionType.CATEGORICAL,
        entity_links=(),
        type_params=None,
        metadata=None,
        semantic_model_reference=SemanticModelReference("listing_scores_source"),
        role_key=role_key,
        requires_role=requires_role,
    )

    assert _role_annotation(dimension) == expected
