from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, Iterable, Optional, Sequence

from metricflow_semantics.model.semantics.element_filter import GroupByItemSetFilter

if TYPE_CHECKING:
    from metricflow_semantics.specs.instance_spec import InstanceSpec


class SpecPattern(ABC):
    """A pattern is used to select specs from a group of candidate specs based on class-defined criteria.

    This could be named SpecFilter as well, but a filter is often used in the context of the WhereFilter.
    """

    @abstractmethod
    def match(self, candidate_specs: Iterable[InstanceSpec]) -> Sequence[InstanceSpec]:
        """Given candidate specs, return the ones that match this pattern."""
        raise NotImplementedError

    def matches_any(self, candidate_specs: Iterable[InstanceSpec]) -> bool:
        """Returns true if this spec matches any of the given specs."""
        return len(self.match(candidate_specs)) > 0

    @property
    def role(self) -> Optional[str]:
        """The role that matching specs must have. None means that only specs without a role match."""
        return None

    def without_role(self) -> SpecPattern:
        """Return a pattern that is identical except that it carries no role."""
        return self

    @property
    def element_pre_filter(self) -> GroupByItemSetFilter:
        """Returns a filter for a `LinkableElementSet` that can reduce the number of items to match.

        i.e. the filter can produce a superset of the elements that will match.
        """
        return GroupByItemSetFilter.create()

    def with_leading_entity_link_dropped(self) -> Optional[SpecPattern]:
        """Return the pattern without its first entity link, or `None` if it has less than 2 entity links.

        The last entity link is kept as it is needed to identify the semantic model of the element.
        """
        return None
