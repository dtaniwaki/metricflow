from __future__ import annotations

import pytest
from metricflow_semantics.model.semantics.element_filter import GroupByItemSetFilter
from metricflow_semantics.model.semantics.role_lookup import UNDECLARED_ROLE_CLASS, RoleEquivalenceClass

_SPECIAL_CLASS = RoleEquivalenceClass.for_declared_role("special")


def test_roleable_only_requires_a_role_class() -> None:  # noqa: D103
    with pytest.raises(ValueError):
        GroupByItemSetFilter.create(roleable_only=True)


def test_including_role_invalid_joins_requires_a_role_class() -> None:  # noqa: D103
    with pytest.raises(ValueError):
        GroupByItemSetFilter.create(include_role_invalid_joins=True)


def test_merge_with_conflicting_role_classes_raises() -> None:  # noqa: D103
    with pytest.raises(ValueError):
        GroupByItemSetFilter.create(role_class=_SPECIAL_CLASS).merge(
            GroupByItemSetFilter.create(role_class=UNDECLARED_ROLE_CLASS)
        )


def test_merge_keeps_the_role_class_and_role_flags() -> None:  # noqa: D103
    merged = GroupByItemSetFilter.create(role_class=_SPECIAL_CLASS, roleable_only=True).merge(
        GroupByItemSetFilter.create(role_class=_SPECIAL_CLASS, include_role_invalid_joins=True)
    )

    assert merged.role_class == _SPECIAL_CLASS
    assert merged.roleable_only
    assert merged.include_role_invalid_joins


def test_merge_with_a_filter_without_a_role_class_keeps_the_role_class() -> None:  # noqa: D103
    merged = GroupByItemSetFilter.create().merge(GroupByItemSetFilter.create(role_class=_SPECIAL_CLASS))

    assert merged.role_class == _SPECIAL_CLASS


def test_declared_classes_sort_before_the_undeclared_class() -> None:  # noqa: D103
    classes = [UNDECLARED_ROLE_CLASS, RoleEquivalenceClass.for_declared_role("b"), _SPECIAL_CLASS]

    assert sorted(classes, key=lambda role_class: role_class.sort_key) == [
        RoleEquivalenceClass.for_declared_role("b"),
        _SPECIAL_CLASS,
        UNDECLARED_ROLE_CLASS,
    ]


def test_undeclared_class_has_no_declared_role() -> None:  # noqa: D103
    assert UNDECLARED_ROLE_CLASS.is_undeclared
    assert not _SPECIAL_CLASS.is_undeclared
    with pytest.raises(ValueError):
        UNDECLARED_ROLE_CLASS.declared_role
