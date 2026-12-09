from __future__ import annotations

from typing import FrozenSet, Iterable, Optional

from metricflow_semantics.model.linkable_element_property import GroupByItemProperty
from metricflow_semantics.model.semantics.role_lookup import RoleEquivalenceClass
from metricflow_semantics.toolkit.dataclass_helpers import fast_frozen_dataclass
from metricflow_semantics.toolkit.merger import Mergeable
from metricflow_semantics.toolkit.mf_logging.lazy_formattable import LazyFormat
from typing_extensions import Self, override


@fast_frozen_dataclass()
class GroupByItemSetFilter(Mergeable):
    """Describes a way to filter the items in a `BaseGroupByItemSet`."""

    # A `None` value for element names means no filtering on element names.
    element_name_allowlist: Optional[FrozenSet[str]] = None
    any_properties_allowlist: FrozenSet[GroupByItemProperty] = GroupByItemProperty.all_properties()
    any_properties_denylist: FrozenSet[GroupByItemProperty] = frozenset()
    # If set, items that need the entity types that a role in this class provides are included.
    role_class: Optional[RoleEquivalenceClass] = None
    # If set, items that do not accept a role are excluded, so they do not compete with the ones that do.
    roleable_only: bool = False
    # If set, joins that are valid without a role but not in `role_class` are not excluded. Used to tell a join that
    # the role makes invalid from an item that does not exist.
    include_role_invalid_joins: bool = False

    def __post_init__(self) -> None:  # noqa: D105
        if self.role_class is None and (self.roleable_only or self.include_role_invalid_joins):
            raise ValueError(
                LazyFormat(
                    "Role-related filters require a role class.",
                    roleable_only=self.roleable_only,
                    include_role_invalid_joins=self.include_role_invalid_joins,
                )
            )

    @staticmethod
    def create(  # noqa: D102
        element_name_allowlist: Optional[Iterable[str]] = None,
        any_properties_allowlist: Iterable[GroupByItemProperty] = GroupByItemProperty.all_properties(),
        any_properties_denylist: Iterable[GroupByItemProperty] = frozenset(),
        role_class: Optional[RoleEquivalenceClass] = None,
        roleable_only: bool = False,
        include_role_invalid_joins: bool = False,
    ) -> GroupByItemSetFilter:
        return GroupByItemSetFilter(
            element_name_allowlist=frozenset(element_name_allowlist) if element_name_allowlist is not None else None,
            any_properties_allowlist=frozenset(any_properties_allowlist),
            any_properties_denylist=frozenset(any_properties_denylist),
            role_class=role_class,
            roleable_only=roleable_only,
            include_role_invalid_joins=include_role_invalid_joins,
        )

    def copy(
        self,
        element_name_allowlist: Optional[FrozenSet[str]] = None,
        any_properties_allowlist: Optional[FrozenSet[GroupByItemProperty]] = None,
        any_properties_denylist: Optional[FrozenSet[GroupByItemProperty]] = None,
    ) -> GroupByItemSetFilter:
        """Create a copy of this with the given non-None fields replaced."""
        return GroupByItemSetFilter(
            element_name_allowlist=element_name_allowlist
            if element_name_allowlist is not None
            else self.element_name_allowlist,
            any_properties_allowlist=any_properties_allowlist
            if any_properties_allowlist is not None
            else self.any_properties_allowlist,
            any_properties_denylist=any_properties_denylist
            if any_properties_denylist is not None
            else self.any_properties_denylist,
            role_class=self.role_class,
            roleable_only=self.roleable_only,
            include_role_invalid_joins=self.include_role_invalid_joins,
        )

    @override
    def merge(self: Self, other: GroupByItemSetFilter) -> GroupByItemSetFilter:
        if self.element_name_allowlist is None and other.element_name_allowlist is None:
            element_names = None
        else:
            element_names = (self.element_name_allowlist or frozenset()).union(
                other.element_name_allowlist or frozenset()
            )
        if self.role_class is not None and other.role_class is not None and self.role_class != other.role_class:
            raise ValueError(
                LazyFormat(
                    "Unable to merge filters for different role classes.",
                    role_class=self.role_class,
                    other_role_class=other.role_class,
                )
            )
        return GroupByItemSetFilter(
            element_name_allowlist=element_names,
            any_properties_allowlist=self.any_properties_allowlist.union(other.any_properties_allowlist),
            any_properties_denylist=self.any_properties_denylist.union(other.any_properties_denylist),
            role_class=self.role_class if self.role_class is not None else other.role_class,
            roleable_only=self.roleable_only or other.roleable_only,
            include_role_invalid_joins=self.include_role_invalid_joins or other.include_role_invalid_joins,
        )

    @classmethod
    @override
    def empty_instance(cls) -> GroupByItemSetFilter:
        return GroupByItemSetFilter.create()

    def without_element_name_allowlist(self) -> GroupByItemSetFilter:
        """Return this filter without the `element_name_allowlist` filter set."""
        return GroupByItemSetFilter.create(
            element_name_allowlist=None,
            any_properties_denylist=self.any_properties_denylist,
            any_properties_allowlist=self.any_properties_allowlist,
            role_class=self.role_class,
            roleable_only=self.roleable_only,
            include_role_invalid_joins=self.include_role_invalid_joins,
        )

    def with_role_class(self, role_class: RoleEquivalenceClass) -> GroupByItemSetFilter:
        """Return this filter with the `role_class` filter replaced."""
        return GroupByItemSetFilter(
            element_name_allowlist=self.element_name_allowlist,
            any_properties_allowlist=self.any_properties_allowlist,
            any_properties_denylist=self.any_properties_denylist,
            role_class=role_class,
            roleable_only=self.roleable_only,
            include_role_invalid_joins=self.include_role_invalid_joins,
        )

    def without_role(self) -> GroupByItemSetFilter:
        """Return this filter without any of the role-related filters set."""
        return GroupByItemSetFilter(
            element_name_allowlist=self.element_name_allowlist,
            any_properties_allowlist=self.any_properties_allowlist,
            any_properties_denylist=self.any_properties_denylist,
        )

    def allow(self, element_name: Optional[str], element_properties: Optional[Iterable[GroupByItemProperty]]) -> bool:
        """Return true if this allows an item with the given name and properties.

        `None` can be specified in cases of incomplete context.
        """
        if element_name is not None:
            allowed_element_name_set = self.element_name_allowlist
            if allowed_element_name_set is not None and element_name not in allowed_element_name_set:
                return False

        if element_properties is not None:
            if self.roleable_only and GroupByItemProperty.ROLEABLE not in element_properties:
                return False
            if len(self.any_properties_allowlist.intersection(element_properties)) == 0:
                return False
            denied_property_set = self.any_properties_denylist
            if denied_property_set and len(denied_property_set.intersection(element_properties)) > 0:
                return False

        return True
