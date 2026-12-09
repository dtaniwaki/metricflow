from __future__ import annotations

import logging
from dataclasses import dataclass
from typing import Optional, Sequence, Tuple

from metricflow_semantics.model.linkable_element_property import GroupByItemProperty
from metricflow_semantics.model.semantic_manifest_lookup import SemanticManifestLookup
from metricflow_semantics.model.semantic_model_derivation import SemanticModelDerivation
from metricflow_semantics.model.semantics.linkable_element import LinkableElementType
from metricflow_semantics.model.semantics.linkable_element_set_base import AnnotatedSpec, BaseGroupByItemSet
from metricflow_semantics.naming.object_builder_scheme import ObjectBuilderNamingScheme
from metricflow_semantics.query.group_by_item.candidate_push_down.push_down_visitor import (
    PushDownResult,
    _PushDownGroupByItemCandidatesVisitor,
)
from metricflow_semantics.query.group_by_item.filter_spec_resolution.filter_location import WhereFilterLocation
from metricflow_semantics.query.group_by_item.resolution_dag.dag import GroupByItemResolutionDag
from metricflow_semantics.query.group_by_item.resolution_dag.resolution_nodes.base_node import GroupByItemResolutionNode
from metricflow_semantics.query.group_by_item.resolution_path import MetricFlowQueryResolutionPath
from metricflow_semantics.query.issues.group_by_item_resolver.ambiguous_group_by_item import AmbiguousGroupByItemIssue
from metricflow_semantics.query.issues.group_by_item_resolver.invalid_role import (
    InvalidRoleIssue,
    InvalidRoleReason,
)
from metricflow_semantics.query.issues.issues_base import (
    MetricFlowQueryResolutionIssueSet,
)
from metricflow_semantics.query.suggestion_generator import QueryItemSuggestionGenerator
from metricflow_semantics.semantic_graph.attribute_resolution.group_by_item_set import (
    GroupByItemSet,
)
from metricflow_semantics.specs.instance_spec import LinkableInstanceSpec
from metricflow_semantics.specs.patterns.metric_time_default_granularity import MetricTimeDefaultGranularityPattern
from metricflow_semantics.specs.patterns.minimum_time_grain import MinimumTimeGrainPattern
from metricflow_semantics.specs.patterns.no_group_by_metric import NoGroupByMetricPattern
from metricflow_semantics.specs.patterns.spec_pattern import SpecPattern
from metricflow_semantics.specs.patterns.typed_patterns import TimeDimensionPattern
from metricflow_semantics.specs.spec_set import InstanceSpecSet, group_specs_by_type
from metricflow_semantics.toolkit.cache.result_cache import ResultCache
from metricflow_semantics.toolkit.mf_logging.lazy_formattable import LazyFormat
from metricflow_semantics.toolkit.mf_logging.pretty_print import mf_pformat
from metricflow_semantics.toolkit.string_helpers import mf_indent
from typing_extensions import override

from metricflow_semantic_interfaces.call_parameter_sets import TimeDimensionCallParameterSet
from metricflow_semantic_interfaces.enum_extension import assert_values_exhausted
from metricflow_semantic_interfaces.naming.keywords import METRIC_TIME_ELEMENT_NAME
from metricflow_semantic_interfaces.references import SemanticModelReference, TimeDimensionReference
from metricflow_semantic_interfaces.type_enums import TimeGranularity

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class GroupByItemResolution(SemanticModelDerivation):
    """Result object that contains matching spec for a potentially ambiguous input to a query.

    e.g. "TimeDimension('metric_time')" -> TimeDimensionSpec('metric_time', DAY)

    Issues found while resolving the input pattern are returned in issue_set.
    """

    # If the spec is None, then the pattern couldn't be resolved
    spec: Optional[LinkableInstanceSpec]
    linkable_element_set: BaseGroupByItemSet
    issue_set: MetricFlowQueryResolutionIssueSet

    @property
    @override
    def derived_from_semantic_models(self) -> Sequence[SemanticModelReference]:
        return self.linkable_element_set.derived_from_semantic_models

    def with_alias(self, alias: Optional[str]) -> GroupByItemResolution:
        """Return a new GroupByItemResolution with the spec's alias field replaced, if a spec is present."""
        return GroupByItemResolution(
            spec=self.spec.with_alias(alias) if self.spec else None,
            linkable_element_set=self.linkable_element_set,
            issue_set=self.issue_set,
        )


@dataclass(frozen=True)
class AvailableGroupByItemsResolution:
    """Result object that contains the available group-by-items for a query."""

    specs: Tuple[LinkableInstanceSpec, ...]
    issue_set: MetricFlowQueryResolutionIssueSet


# Cache key type for resolve_available_items: (resolution_node_id, tuple of pattern_ids, role)
_AvailableItemsCacheKey = Tuple[int, Tuple[int, ...], Optional[str]]


@dataclass(frozen=True)
class _RolePushDownResult:
    push_down_result: PushDownResult
    # True if the only candidates are behind a join that the role makes invalid.
    join_invalid_in_role: bool


class GroupByItemResolver:
    """Resolves group-by items for potentially ambiguous inputs that are specified in queries / filters."""

    def __init__(  # noqa: D107
        self,
        manifest_lookup: SemanticManifestLookup,
        resolution_dag: GroupByItemResolutionDag,
    ) -> None:
        self._manifest_lookup = manifest_lookup
        self._resolution_dag = resolution_dag
        # Cache for resolve_available_items to avoid repeated expensive DAG traversals
        self._available_items_cache: ResultCache[
            _AvailableItemsCacheKey, AvailableGroupByItemsResolution
        ] = ResultCache()

    def resolve_matching_item_for_querying(
        self,
        spec_pattern: SpecPattern,
        suggestion_generator: Optional[QueryItemSuggestionGenerator],
    ) -> GroupByItemResolution:
        """Returns the spec that corresponds to the one described by spec_pattern and is valid for the query.

        For queries, if the pattern matches to a spec for the same element at different grains, the spec with the finest
        common grain is returned, unless the spec is metric_time, in which case the default grain is returned.
        """
        role = spec_pattern.role
        role_push_down_result = self._push_down(
            resolution_node=self._resolution_dag.sink_node,
            source_spec_patterns=(spec_pattern.without_role(), NoGroupByMetricPattern()),
            suggestion_generator=suggestion_generator,
            filter_location=None,
            role=role,
        )
        push_down_result = role_push_down_result.push_down_result

        if push_down_result.candidate_set.num_candidates == 0:
            return GroupByItemResolution(
                spec=None,
                linkable_element_set=GroupByItemSet(),
                issue_set=push_down_result.issue_set,
            )

        for candidate_filter in (
            # Default pattern must come first to avoid removing default grain options prematurely.
            MetricTimeDefaultGranularityPattern(push_down_result.max_metric_default_time_granularity),
            MinimumTimeGrainPattern(),
        ):
            push_down_result = push_down_result.filter_candidates_by_pattern(candidate_filter)

        logger.debug(
            LazyFormat(
                lambda: f"Spec pattern:\n"
                f"{mf_indent(mf_pformat(spec_pattern))}\n"
                f"was resolved to:\n"
                f"{mf_indent(mf_pformat(push_down_result.candidate_set.specs))}"
            )
        )
        if push_down_result.candidate_set.num_candidates > 1:
            return GroupByItemResolution(
                spec=None,
                linkable_element_set=GroupByItemSet(),
                issue_set=push_down_result.issue_set.add_issue(
                    AmbiguousGroupByItemIssue.from_parameters(
                        candidate_set=push_down_result.candidate_set,
                        query_resolution_path=MetricFlowQueryResolutionPath.from_path_item(
                            self._resolution_dag.sink_node
                        ),
                    )
                ),
            )

        return self._resolution_for_single_candidate(
            push_down_result=push_down_result,
            join_invalid_in_role=role_push_down_result.join_invalid_in_role,
            role=role,
            suggestion_generator=suggestion_generator,
            resolution_node=self._resolution_dag.sink_node,
        )

    def resolve_matching_item_for_filters(
        self,
        input_str: str,
        spec_pattern: SpecPattern,
        resolution_node: GroupByItemResolutionNode,
        filter_location: WhereFilterLocation,
    ) -> GroupByItemResolution:
        """Returns the spec that matches the spec_pattern associated with the filter in the given node.

        The input_str is a string representation of the input for use in generating suggestions for errors.

        e.g. if the query has a where filter like "{{ TimeDimension('metric_time') }} = '2020-01-01'", then to resolve
        the spec for TimeDimension('metric_time'), the resolution node would be a QueryGroupByItemResolutionNode() from
        the DAG used in the initialization of this resolver.
        """
        suggestion_generator = QueryItemSuggestionGenerator(
            input_naming_scheme=ObjectBuilderNamingScheme(),
            input_str=input_str,
            candidate_filters=QueryItemSuggestionGenerator.FILTER_ITEM_CANDIDATE_FILTERS,
        )

        role = spec_pattern.role
        role_push_down_result = self._push_down(
            resolution_node=resolution_node,
            source_spec_patterns=(spec_pattern.without_role(),),
            suggestion_generator=suggestion_generator,
            filter_location=filter_location,
            role=role,
        )
        push_down_result = role_push_down_result.push_down_result

        for candidate_filter in (
            # Default pattern must come first to avoid removing default grain options prematurely.
            MetricTimeDefaultGranularityPattern(push_down_result.max_metric_default_time_granularity),
            MinimumTimeGrainPattern(),
        ):
            push_down_result = push_down_result.filter_candidates_by_pattern(candidate_filter)

        if push_down_result.candidate_set.num_candidates == 0:
            return GroupByItemResolution(
                spec=None,
                linkable_element_set=GroupByItemSet(),
                issue_set=push_down_result.issue_set,
            )

        if push_down_result.candidate_set.num_candidates > 1:
            return GroupByItemResolution(
                spec=None,
                linkable_element_set=GroupByItemSet(),
                issue_set=push_down_result.issue_set.add_issue(
                    AmbiguousGroupByItemIssue.from_parameters(
                        candidate_set=push_down_result.candidate_set,
                        query_resolution_path=MetricFlowQueryResolutionPath.from_path_item(
                            self._resolution_dag.sink_node
                        ),
                    )
                ),
            )

        return self._resolution_for_single_candidate(
            push_down_result=push_down_result,
            join_invalid_in_role=role_push_down_result.join_invalid_in_role,
            role=role,
            suggestion_generator=suggestion_generator,
            resolution_node=resolution_node,
        )

    def _push_down(
        self,
        resolution_node: GroupByItemResolutionNode,
        source_spec_patterns: Sequence[SpecPattern],
        suggestion_generator: Optional[QueryItemSuggestionGenerator],
        filter_location: Optional[WhereFilterLocation],
        role: Optional[str],
    ) -> _RolePushDownResult:
        """Push the candidates matching the patterns to the given node.

        With a role, the items that accept one are the only candidates so that an item with the same name from a
        semantic model without a role key does not make the match ambiguous. If none of them match, the items that
        do not accept a role are considered so that the issue can say why the role can't be bound. Last, the items
        behind a join that the role makes invalid are considered for the same reason.
        """
        attempts: Sequence[Tuple[bool, bool]]
        if role is None:
            attempts = ((False, False),)
        else:
            attempts = ((True, False), (False, False), (False, True))
        push_down_result: Optional[PushDownResult] = None
        include_role_invalid_joins = False
        for roleable_only, include_role_invalid_joins in attempts:
            push_down_result = resolution_node.accept(
                _PushDownGroupByItemCandidatesVisitor(
                    manifest_lookup=self._manifest_lookup,
                    source_spec_patterns=source_spec_patterns,
                    group_by_item_resolver=self,
                    suggestion_generator=suggestion_generator,
                    filter_location=filter_location,
                    role=role,
                    roleable_only=roleable_only,
                    include_role_invalid_joins=include_role_invalid_joins,
                )
            )
            if push_down_result.candidate_set.num_candidates > 0:
                break
        assert push_down_result is not None
        return _RolePushDownResult(
            push_down_result=push_down_result,
            join_invalid_in_role=include_role_invalid_joins and push_down_result.candidate_set.num_candidates > 0,
        )

    def _resolution_for_single_candidate(
        self,
        push_down_result: PushDownResult,
        join_invalid_in_role: bool,
        role: Optional[str],
        suggestion_generator: Optional[QueryItemSuggestionGenerator],
        resolution_node: GroupByItemResolutionNode,
    ) -> GroupByItemResolution:
        """Return the resolution for a push-down result with exactly one candidate, binding the role if there is one."""
        candidate_set = push_down_result.candidate_set
        if role is None:
            return GroupByItemResolution(
                spec=candidate_set.specs[0],
                linkable_element_set=candidate_set.linkable_element_set,
                issue_set=push_down_result.issue_set,
            )

        annotated_spec = candidate_set.linkable_element_set.annotated_specs[0]
        undeclared_value_suggestions = self._undeclared_value_suggestions(annotated_spec, role)
        invalid_role_reason = (
            InvalidRoleReason.VALUE_NOT_DECLARED
            if undeclared_value_suggestions is not None
            else (
                InvalidRoleReason.JOIN_INVALID_IN_ROLE
                if join_invalid_in_role
                else self._invalid_role_reason(annotated_spec)
            )
        )
        if invalid_role_reason is not None:
            input_suggestions: Sequence[str] = ()
            if undeclared_value_suggestions is not None:
                input_suggestions = undeclared_value_suggestions
            elif suggestion_generator is not None:
                input_suggestions = suggestion_generator.input_suggestions(
                    self.resolve_available_items(
                        resolution_node=resolution_node,
                        source_spec_patterns=suggestion_generator.candidate_filters,
                        role=role,
                    ).specs
                )
            return GroupByItemResolution(
                spec=None,
                linkable_element_set=GroupByItemSet(),
                issue_set=push_down_result.issue_set.add_issue(
                    InvalidRoleIssue.create(
                        reason=invalid_role_reason,
                        role=role,
                        query_resolution_path=MetricFlowQueryResolutionPath.from_path_item(
                            self._resolution_dag.sink_node
                        ),
                        input_suggestions=input_suggestions,
                    )
                ),
            )

        role_bound_annotated_spec = annotated_spec.with_role(role)
        return GroupByItemResolution(
            spec=role_bound_annotated_spec.spec,
            linkable_element_set=GroupByItemSet(annotated_specs=(role_bound_annotated_spec,)),
            issue_set=push_down_result.issue_set,
        )

    def _undeclared_value_suggestions(self, annotated_spec: AnnotatedSpec, role: str) -> Optional[Tuple[str, ...]]:
        """Return the declared values as suggestions if the item's role key declares values without the role."""
        if annotated_spec.role_key is None or annotated_spec.element_type not in (
            LinkableElementType.DIMENSION,
            LinkableElementType.TIME_DIMENSION,
        ):
            return None
        role_lookup = self._manifest_lookup.role_lookup
        naming_scheme = ObjectBuilderNamingScheme()
        for model_name in annotated_spec.origin_semantic_model_names:
            role_key = role_lookup.role_key_for_dimension(model_name, annotated_spec.role_key)
            if role_key is None or role_key.allows(role):
                continue
            suggestions = (
                naming_scheme.input_str(annotated_spec.with_role(declared_value).spec)
                for declared_value in role_key.allowed_values
            )
            return tuple(suggestion for suggestion in suggestions if suggestion is not None)
        return None

    @staticmethod
    def _invalid_role_reason(annotated_spec: AnnotatedSpec) -> Optional[InvalidRoleReason]:
        element_type = annotated_spec.element_type
        if element_type is LinkableElementType.ENTITY:
            return InvalidRoleReason.ENTITY
        elif element_type is LinkableElementType.METRIC:
            return InvalidRoleReason.GROUP_BY_METRIC
        elif element_type is LinkableElementType.DIMENSION or element_type is LinkableElementType.TIME_DIMENSION:
            if GroupByItemProperty.METRIC_TIME in annotated_spec.property_set:
                return InvalidRoleReason.METRIC_TIME
            if annotated_spec.role_key is None:
                return InvalidRoleReason.NOT_ROLEABLE
            return None
        else:
            assert_values_exhausted(element_type)

    def resolve_available_items(
        self,
        resolution_node: Optional[GroupByItemResolutionNode] = None,
        source_spec_patterns: Sequence[SpecPattern] = (),
        role: Optional[str] = None,
    ) -> AvailableGroupByItemsResolution:
        """Return all available group-by-items at a given node.

        By default, the query node is used, so this will return the available group-by-items that can be used in a
        query.

        Results are cached to avoid repeated expensive DAG traversals when called multiple times
        with the same arguments during a single query resolution.

        If a role is given, the result contains the items that accept a role, with the role bound.
        """
        if resolution_node is None:
            resolution_node = self._resolution_dag.sink_node

        # Create cache key from node id and pattern ids
        cache_key: _AvailableItemsCacheKey = (id(resolution_node), tuple(id(p) for p in source_spec_patterns), role)
        cache_result = self._available_items_cache.get(cache_key)
        if cache_result:
            return cache_result.value

        push_down_visitor = _PushDownGroupByItemCandidatesVisitor(
            manifest_lookup=self._manifest_lookup,
            source_spec_patterns=source_spec_patterns,
            group_by_item_resolver=self,
            suggestion_generator=None,
            role=role,
            roleable_only=role is not None,
        )

        push_down_result: PushDownResult = resolution_node.accept(push_down_visitor)

        specs: Tuple[LinkableInstanceSpec, ...]
        if role is None:
            specs = tuple(push_down_result.candidate_set.specs)
        else:
            specs = tuple(
                annotated_spec.with_role(role).spec
                for annotated_spec in push_down_result.candidate_set.linkable_element_set.annotated_specs
                if annotated_spec.role_key is not None
            )
        result = AvailableGroupByItemsResolution(
            specs=specs,
            issue_set=push_down_result.issue_set,
        )

        return self._available_items_cache.set_and_get(cache_key, result)

    def resolve_min_metric_time_grain(self) -> TimeGranularity:
        """Returns the finest base time grain of metric_time for querying."""
        metric_time_grain_resolution = self.resolve_matching_item_for_querying(
            spec_pattern=TimeDimensionPattern.from_call_parameter_set(
                TimeDimensionCallParameterSet(
                    entity_path=(),
                    time_dimension_reference=TimeDimensionReference(element_name=METRIC_TIME_ELEMENT_NAME),
                )
            ),
            suggestion_generator=None,
        )
        metric_time_spec_set = (
            group_specs_by_type((metric_time_grain_resolution.spec,))
            if metric_time_grain_resolution.spec is not None
            else InstanceSpecSet.empty_instance()
        )
        if (
            len(metric_time_spec_set.time_dimension_specs) != 1
            or metric_time_spec_set.time_dimension_specs[0].time_granularity is None
        ):
            raise RuntimeError(
                f"The grain for {repr(METRIC_TIME_ELEMENT_NAME)} could not be resolved. Got spec "
                f"{metric_time_grain_resolution.spec} and issues:\n\n"
                f"{mf_indent(mf_pformat(metric_time_grain_resolution.issue_set))}"
            )
        return metric_time_spec_set.time_dimension_specs[0].time_granularity.base_granularity
