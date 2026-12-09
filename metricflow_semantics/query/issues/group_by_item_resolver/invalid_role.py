from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Sequence, Tuple

from metricflow_semantics.query.group_by_item.resolution_path import MetricFlowQueryResolutionPath
from metricflow_semantics.query.issues.issues_base import (
    MetricFlowQueryIssueType,
    MetricFlowQueryResolutionIssue,
)
from metricflow_semantics.query.resolver_inputs.base_resolver_inputs import MetricFlowQueryResolverInput
from metricflow_semantics.toolkit.mf_logging.pretty_print import PrettyFormatDictOption, mf_pformat
from metricflow_semantics.toolkit.string_helpers import mf_indent
from typing_extensions import override


class InvalidRoleReason(Enum):
    """Why a role can't be bound to the item that the input resolved to."""

    NOT_ROLEABLE = "not_roleable"
    METRIC_TIME = "metric_time"
    ENTITY = "entity"
    GROUP_BY_METRIC = "group_by_metric"
    JOIN_INVALID_IN_ROLE = "join_invalid_in_role"
    VALUE_NOT_DECLARED = "value_not_declared"

    @property
    def description(self) -> str:  # noqa: D102
        if self is InvalidRoleReason.NOT_ROLEABLE:
            return (
                "The item does not accept a role. Items of a semantic model without a role key, and the role key"
                " dimension itself, do not."
            )
        elif self is InvalidRoleReason.METRIC_TIME:
            return "`metric_time` is not defined by a semantic model, so it does not accept a role."
        elif self is InvalidRoleReason.ENTITY:
            return "Entities do not accept a role. A role can only be bound to a dimension or a time dimension."
        elif self is InvalidRoleReason.GROUP_BY_METRIC:
            return "Group-by metrics do not accept a role. A role can only be bound to a dimension or a time dimension."
        elif self is InvalidRoleReason.JOIN_INVALID_IN_ROLE:
            return (
                "The role changes the type of an entity that the semantic model of the item is joined with, which"
                " makes the join invalid."
            )
        elif self is InvalidRoleReason.VALUE_NOT_DECLARED:
            return (
                "The role key of the semantic model of the item declares its values, and the role is not one of them."
            )
        else:
            raise RuntimeError(f"Unhandled reason: {self}")


@dataclass(frozen=True)
class InvalidRoleIssue(MetricFlowQueryResolutionIssue):
    """Describes an issue with the query where a role is bound to an item that does not accept one."""

    reason: InvalidRoleReason
    role: str
    suggestions: Tuple[str, ...]

    @staticmethod
    def create(  # noqa: D102
        reason: InvalidRoleReason,
        role: str,
        query_resolution_path: MetricFlowQueryResolutionPath,
        input_suggestions: Sequence[str],
    ) -> InvalidRoleIssue:
        return InvalidRoleIssue(
            issue_type=MetricFlowQueryIssueType.ERROR,
            parent_issues=(),
            query_resolution_path=query_resolution_path,
            reason=reason,
            role=role,
            suggestions=tuple(input_suggestions),
        )

    @override
    def ui_description(self, associated_input: MetricFlowQueryResolverInput) -> str:
        lines = [f"The role {repr(self.role)} can't be used with the given input. {self.reason.description}"]
        if len(self.suggestions) > 0:
            suggestions_header = (
                "Declared values:"
                if self.reason is InvalidRoleReason.VALUE_NOT_DECLARED
                else "Items that accept a role:"
            )
            lines.append(
                f"\n{suggestions_header}\n"
                f"{mf_indent(mf_pformat(list(self.suggestions), format_option=PrettyFormatDictOption(max_line_length=80)))}"
            )
        return "\n".join(lines)

    @override
    def with_path_prefix(self, path_prefix: MetricFlowQueryResolutionPath) -> InvalidRoleIssue:
        return InvalidRoleIssue(
            issue_type=self.issue_type,
            parent_issues=tuple(issue.with_path_prefix(path_prefix) for issue in self.parent_issues),
            query_resolution_path=self.query_resolution_path.with_path_prefix(path_prefix),
            reason=self.reason,
            role=self.role,
            suggestions=self.suggestions,
        )
