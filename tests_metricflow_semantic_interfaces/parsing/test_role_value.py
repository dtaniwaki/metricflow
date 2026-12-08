from __future__ import annotations

import pytest

from metricflow_semantic_interfaces.naming.role import is_valid_role_value


@pytest.mark.parametrize("value", ["cleanliness", "role_3", "3", "a", "a_b_c", "0_1"])
def test_valid_role_values(value: str) -> None:  # noqa: D103
    assert is_valid_role_value(value)


@pytest.mark.parametrize("value", ["", "a__b", "_a", "a_", "_", "A", "a-b", "a b", "a\n", "é", "a.b"])
def test_invalid_role_values(value: str) -> None:  # noqa: D103
    assert not is_valid_role_value(value)
