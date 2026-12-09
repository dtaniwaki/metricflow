from __future__ import annotations

import re

from metricflow_semantic_interfaces.errors import InvalidQuerySyntax

# The value of `values` in a role key that leaves the allowed role values to be decided at query time.
DYNAMIC_ROLE_VALUES = "dynamic"

# A role value is appended to dunder-separated names, so it must not contain `__` or start / end with `_`.
# e.g. `cleanliness`, `role_3` and `3` are valid; `a__b`, `_a`, `a_` and `A` are not.
_ROLE_VALUE_REGEX = re.compile(r"[a-z0-9]+(?:_[a-z0-9]+)*")


def is_valid_role_value(value: str) -> bool:
    """Returns true if the role value is lowercase letters and digits, optionally separated by single underscores."""
    return _ROLE_VALUE_REGEX.fullmatch(value) is not None


def check_role_value(role: str) -> None:
    """Raise `InvalidQuerySyntax` if the role value is not valid."""
    if not is_valid_role_value(role):
        raise InvalidQuerySyntax(
            f"The role {role!r} is invalid. A role value must be lowercase letters and digits, optionally separated by "
            f"single underscores (e.g. `cleanliness`, `role_3`)."
        )
