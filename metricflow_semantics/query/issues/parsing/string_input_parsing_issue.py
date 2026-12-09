from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from metricflow_semantics.query.group_by_item.resolution_path import MetricFlowQueryResolutionPath
from metricflow_semantics.query.issues.issues_base import (
    MetricFlowQueryIssueType,
    MetricFlowQueryResolutionIssue,
)
from metricflow_semantics.query.resolver_inputs.base_resolver_inputs import MetricFlowQueryResolverInput
from typing_extensions import override


@dataclass(frozen=True)
class StringInputParsingIssue(MetricFlowQueryResolutionIssue):
    """Describe an issue with the query where the input string doesn't match one of the known naming schemes."""

    input_str: str
    # Why the input is invalid, if the input has a reason that its author can act on.
    reason: Optional[str] = None

    @staticmethod
    def from_parameters(input_str: str, reason: Optional[str] = None) -> StringInputParsingIssue:  # noqa: D102
        return StringInputParsingIssue(
            issue_type=MetricFlowQueryIssueType.ERROR,
            parent_issues=(),
            query_resolution_path=MetricFlowQueryResolutionPath.empty_instance(),
            input_str=input_str,
            reason=reason,
        )

    @override
    def ui_description(self, associated_input: MetricFlowQueryResolverInput) -> str:
        description = f"The input {repr(self.input_str)} does not match any of the known formats."
        if self.reason is None:
            return description
        return f"{description} {self.reason}"

    @override
    def with_path_prefix(self, path_prefix: MetricFlowQueryResolutionPath) -> StringInputParsingIssue:
        return StringInputParsingIssue(
            issue_type=self.issue_type,
            parent_issues=tuple(issue.with_path_prefix(path_prefix) for issue in self.parent_issues),
            query_resolution_path=self.query_resolution_path.with_path_prefix(path_prefix),
            input_str=self.input_str,
            reason=self.reason,
        )
