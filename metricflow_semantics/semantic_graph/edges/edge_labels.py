from __future__ import annotations

import logging
from functools import cached_property
from typing import Optional

from metricflow_semantics.toolkit.dataclass_helpers import fast_frozen_dataclass
from metricflow_semantics.toolkit.mf_graph.comparable import ComparisonKey
from metricflow_semantics.toolkit.mf_graph.graph_labeling import MetricFlowGraphLabel
from metricflow_semantics.toolkit.singleton import Singleton
from typing_extensions import override

logger = logging.getLogger(__name__)


@fast_frozen_dataclass(order=False)
class CumulativeMetricLabel(MetricFlowGraphLabel, Singleton):
    """Label for an edge from a cumulative-metric node to a simple-metric node.

    This label is helpful for addressing special cases with cumulative metrics (e.g. ability to query by date part).
    """

    @classmethod
    def get_instance(cls) -> CumulativeMetricLabel:  # noqa: D102
        return cls._get_instance()


@fast_frozen_dataclass(order=False)
class DenyDatePartLabel(MetricFlowGraphLabel, Singleton):
    """Label for edges that, when added to a path, should not allow querying of the date part."""

    @classmethod
    def get_instance(cls) -> DenyDatePartLabel:  # noqa: D102
        return cls._get_instance()


@fast_frozen_dataclass(order=False)
class DenyEntityKeyQueryResolutionLabel(MetricFlowGraphLabel, Singleton):
    """Label for edges that, when added to a path, should not allow querying of only the entity-key attributes.

    e.g. for time-offset metrics, the successor edges have this label as those metrics must be queried with
    `metric_time` and it is not possible to query the metric only for entity-key attributes.
    """

    @classmethod
    def get_instance(cls) -> DenyEntityKeyQueryResolutionLabel:  # noqa: D102
        return cls._get_instance()


@fast_frozen_dataclass(order=False)
class ConversionMetricLabel(MetricFlowGraphLabel, Singleton):
    """Label for successor edges from a conversion metric to the input conversion metric node."""

    @classmethod
    def get_instance(cls) -> ConversionMetricLabel:  # noqa: D102
        return cls._get_instance()


@fast_frozen_dataclass(order=False)
class DenyVisibleAttributesLabel(MetricFlowGraphLabel, Singleton):
    """Label for edges that, when added to a path, should not affect visibility of group-by items.

    e.g. for conversion metrics, the edge from the conversion-metric node to the conversion-measure node is given this
    label as the conversion measure does not affect the available group-by items for the metric.
    """

    @classmethod
    def get_instance(cls) -> DenyVisibleAttributesLabel:  # noqa: D102
        return cls._get_instance()


@fast_frozen_dataclass(order=False)
class RoleOnlyJoinLabel(MetricFlowGraphLabel, Singleton):
    """Label for edges that join a semantic model using the entity type that a role provides.

    A path with such an edge is only valid for a query that binds a role to the item.
    """

    @classmethod
    def get_instance(cls) -> RoleOnlyJoinLabel:  # noqa: D102
        return cls._get_instance()


@fast_frozen_dataclass(order=False)
class RoleClassLabel(MetricFlowGraphLabel, Singleton):
    """Label for edges that are only valid for the role values in one equivalence class.

    `declared_role = None` is the class of all values that have no declared override.
    """

    declared_role: Optional[str]

    @classmethod
    def get_instance(cls, declared_role: Optional[str]) -> RoleClassLabel:  # noqa: D102
        return cls._get_instance(declared_role=declared_role)

    @cached_property
    @override
    def comparison_key(self) -> ComparisonKey:
        return (self.declared_role is None, self.declared_role or "")
