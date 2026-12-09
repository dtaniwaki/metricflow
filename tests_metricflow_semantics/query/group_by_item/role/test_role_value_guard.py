from __future__ import annotations

from typing import Callable, Optional, Sequence

import pytest
from metricflow_semantics.errors.error_classes import InvalidQueryException
from metricflow_semantics.model.semantic_manifest_lookup import SemanticManifestLookup
from metricflow_semantics.naming.object_builder_scheme import ObjectBuilderNamingScheme
from metricflow_semantics.query.group_by_item.group_by_item_resolver import GroupByItemResolution, GroupByItemResolver
from metricflow_semantics.query.group_by_item.resolution_dag.dag_builder import GroupByItemResolutionDagBuilder
from metricflow_semantics.query.issues.group_by_item_resolver.invalid_role import (
    InvalidRoleIssue,
    InvalidRoleReason,
)
from metricflow_semantics.query.query_parser import MetricFlowQueryParser
from metricflow_semantics.query.suggestion_generator import QueryItemSuggestionGenerator
from metricflow_semantics.specs.query_param_implementations import (
    DimensionOrEntityParameter,
    OrderByParameter,
    SavedQueryParameter,
    TimeDimensionParameter,
)

from metricflow_semantic_interfaces.implementations.filters.where_filter import (
    PydanticWhereFilter,
    PydanticWhereFilterIntersection,
)
from metricflow_semantic_interfaces.implementations.saved_query import (
    PydanticSavedQuery,
    PydanticSavedQueryQueryParams,
)
from metricflow_semantic_interfaces.implementations.semantic_manifest import PydanticSemanticManifest
from metricflow_semantic_interfaces.references import MetricReference

REFUSED_VALUE = "never_declared"
EXPECTED_SUGGESTIONS = (
    "Dimension('listing__score_value', role='peer')",
    "Dimension('listing__score_value', role='special')",
)


def _group_by(role: str) -> str:
    return f"Dimension('listing__score_value', role='{role}')"


def _where(role: str) -> str:
    return f"{{{{ {_group_by(role)} }}}} = '1'"


def _assert_refused(exc_info: pytest.ExceptionInfo[InvalidQueryException]) -> None:
    message = str(exc_info.value)
    assert f"The role '{REFUSED_VALUE}' can't be used with the given input." in message
    assert "Declared values:" in message
    for suggestion in EXPECTED_SUGGESTIONS:
        assert suggestion in message


def _parser(lookup: SemanticManifestLookup) -> MetricFlowQueryParser:
    return MetricFlowQueryParser(lookup)


def test_refused_in_group_by_string(sg_06_role_key_manifest_lookup: SemanticManifestLookup) -> None:  # noqa: D103
    with pytest.raises(InvalidQueryException) as exc_info:
        _parser(sg_06_role_key_manifest_lookup).parse_and_validate_query(
            metric_names=("bookings",), group_by_names=(_group_by(REFUSED_VALUE),)
        )

    _assert_refused(exc_info)


def test_refused_time_dimension_in_group_by_string(  # noqa: D103
    sg_06_role_key_manifest_lookup: SemanticManifestLookup,
) -> None:
    with pytest.raises(InvalidQueryException) as exc_info:
        _parser(sg_06_role_key_manifest_lookup).parse_and_validate_query(
            metric_names=("bookings",),
            group_by_names=(f"TimeDimension('listing__scored_at', 'day', role='{REFUSED_VALUE}')",),
        )

    message = str(exc_info.value)
    assert "Declared values:" in message
    assert "TimeDimension('listing__scored_at', 'day', role='peer')" in message


def test_refused_in_group_by_python_api(sg_06_role_key_manifest_lookup: SemanticManifestLookup) -> None:  # noqa: D103
    with pytest.raises(InvalidQueryException) as exc_info:
        _parser(sg_06_role_key_manifest_lookup).parse_and_validate_query(
            metric_names=("bookings",),
            group_by=(DimensionOrEntityParameter(name="listing__score_value", role=REFUSED_VALUE),),
        )

    _assert_refused(exc_info)


def test_refused_time_dimension_in_group_by_python_api(  # noqa: D103
    sg_06_role_key_manifest_lookup: SemanticManifestLookup,
) -> None:
    with pytest.raises(InvalidQueryException) as exc_info:
        _parser(sg_06_role_key_manifest_lookup).parse_and_validate_query(
            metric_names=("bookings",),
            group_by=(TimeDimensionParameter(name="listing__scored_at", grain="day", role=REFUSED_VALUE),),
        )

    assert "Declared values:" in str(exc_info.value)


def test_refused_in_where_filter(sg_06_role_key_manifest_lookup: SemanticManifestLookup) -> None:  # noqa: D103
    with pytest.raises(InvalidQueryException) as exc_info:
        _parser(sg_06_role_key_manifest_lookup).parse_and_validate_query(
            metric_names=("bookings",),
            group_by_names=(_group_by("peer"),),
            where_constraint_strs=(_where(REFUSED_VALUE),),
        )

    _assert_refused(exc_info)


def test_refused_in_where_filter_without_group_by(  # noqa: D103
    sg_06_role_key_manifest_lookup: SemanticManifestLookup,
) -> None:
    with pytest.raises(InvalidQueryException) as exc_info:
        _parser(sg_06_role_key_manifest_lookup).parse_and_validate_query(
            metric_names=("bookings",),
            where_constraints=(PydanticWhereFilter(where_sql_template=_where(REFUSED_VALUE)),),
        )

    _assert_refused(exc_info)


def test_refused_in_order_by_string(sg_06_role_key_manifest_lookup: SemanticManifestLookup) -> None:  # noqa: D103
    with pytest.raises(InvalidQueryException) as exc_info:
        _parser(sg_06_role_key_manifest_lookup).parse_and_validate_query(
            metric_names=("bookings",),
            group_by_names=(_group_by(REFUSED_VALUE),),
            order_by_names=(_group_by(REFUSED_VALUE),),
        )

    _assert_refused(exc_info)


def test_order_by_item_with_refused_value_outside_the_query_is_refused(  # noqa: D103
    sg_06_role_key_manifest_lookup: SemanticManifestLookup,
) -> None:
    with pytest.raises(InvalidQueryException) as exc_info:
        _parser(sg_06_role_key_manifest_lookup).parse_and_validate_query(
            metric_names=("bookings",),
            group_by_names=(_group_by("peer"),),
            order_by_names=(_group_by(REFUSED_VALUE),),
        )

    assert "order-by item" in str(exc_info.value)


def test_refused_in_order_by_python_api(sg_06_role_key_manifest_lookup: SemanticManifestLookup) -> None:  # noqa: D103
    with pytest.raises(InvalidQueryException) as exc_info:
        _parser(sg_06_role_key_manifest_lookup).parse_and_validate_query(
            metric_names=("bookings",),
            group_by_names=(_group_by(REFUSED_VALUE),),
            order_by=(
                OrderByParameter(order_by=DimensionOrEntityParameter(name="listing__score_value", role=REFUSED_VALUE)),
            ),
        )

    _assert_refused(exc_info)


def _manifest_with_saved_query(
    manifest: PydanticSemanticManifest,
    group_by: Sequence[str] = (),
    where: Optional[str] = None,
    order_by: Sequence[str] = (),
) -> PydanticSemanticManifest:
    manifest_copy = manifest.copy(deep=True)
    manifest_copy.saved_queries = [
        PydanticSavedQuery(
            name="role_saved_query",
            query_params=PydanticSavedQueryQueryParams(
                metrics=["bookings"],
                group_by=list(group_by),
                order_by=list(order_by),
                where=(
                    PydanticWhereFilterIntersection(where_filters=[PydanticWhereFilter(where_sql_template=where)])
                    if where is not None
                    else None
                ),
            ),
        )
    ]
    return manifest_copy


@pytest.mark.parametrize(
    ("group_by", "where", "order_by"),
    [
        ((_group_by(REFUSED_VALUE),), None, ()),
        ((_group_by("peer"),), _where(REFUSED_VALUE), ()),
        ((_group_by(REFUSED_VALUE),), None, (_group_by(REFUSED_VALUE),)),
    ],
    ids=["group_by", "where", "order_by"],
)
def test_refused_in_saved_query(  # noqa: D103
    sg_06_role_key_manifest: PydanticSemanticManifest,
    group_by: Sequence[str],
    where: Optional[str],
    order_by: Sequence[str],
) -> None:
    lookup = SemanticManifestLookup(
        _manifest_with_saved_query(sg_06_role_key_manifest, group_by=group_by, where=where, order_by=order_by)
    )

    with pytest.raises(InvalidQueryException) as exc_info:
        _parser(lookup).parse_and_validate_saved_query(saved_query_parameter=SavedQueryParameter("role_saved_query"))

    _assert_refused(exc_info)


def test_saved_query_with_declared_value_is_accepted(  # noqa: D103
    sg_06_role_key_manifest: PydanticSemanticManifest,
) -> None:
    lookup = SemanticManifestLookup(
        _manifest_with_saved_query(
            sg_06_role_key_manifest,
            group_by=[_group_by("peer")],
            where=_where("peer"),
            order_by=[_group_by("peer")],
        )
    )

    result = _parser(lookup).parse_and_validate_saved_query(
        saved_query_parameter=SavedQueryParameter("role_saved_query")
    )

    assert result.query_spec.dimension_specs[0].role == "peer"


@pytest.mark.parametrize(
    "parse",
    [
        lambda parser: parser.parse_and_validate_query(metric_names=("bookings",), group_by_names=(_group_by("peer"),)),
        lambda parser: parser.parse_and_validate_query(
            metric_names=("bookings",),
            group_by=(DimensionOrEntityParameter(name="listing__score_value", role="peer"),),
        ),
        lambda parser: parser.parse_and_validate_query(
            metric_names=("bookings",),
            group_by_names=(_group_by("peer"),),
            where_constraint_strs=(_where("peer"),),
            order_by_names=(_group_by("peer"),),
        ),
    ],
    ids=["string", "python_api", "where_and_order_by"],
)
def test_declared_value_is_accepted(  # noqa: D103
    sg_06_role_key_manifest_lookup: SemanticManifestLookup,
    parse: Callable[[MetricFlowQueryParser], object],
) -> None:
    parse(_parser(sg_06_role_key_manifest_lookup))


def test_dynamic_key_accepts_any_valid_value(  # noqa: D103
    sg_06_role_key_manifest_lookup: SemanticManifestLookup,
) -> None:
    for role in ("never_declared", "another_one", "peer"):
        item = f"Dimension('owner__owner_rating', entity_path=['listing'], role='{role}')"
        result = _parser(sg_06_role_key_manifest_lookup).parse_and_validate_query(
            metric_names=("bookings",),
            group_by_names=(item,),
            where_constraint_strs=(f"{{{{ {item} }}}} = '1'",),
        )
        assert result.query_spec.dimension_specs[0].role == role


def test_resolver_reports_the_reason_and_declared_values(  # noqa: D103
    sg_06_role_key_manifest_lookup: SemanticManifestLookup,
) -> None:
    lookup = sg_06_role_key_manifest_lookup
    dag = GroupByItemResolutionDagBuilder(manifest_lookup=lookup).build(
        metric_references=(MetricReference("bookings"),), where_filter_intersection=None
    )
    input_str = _group_by(REFUSED_VALUE)

    resolution: GroupByItemResolution = GroupByItemResolver(
        manifest_lookup=lookup, resolution_dag=dag
    ).resolve_matching_item_for_querying(
        spec_pattern=ObjectBuilderNamingScheme().spec_pattern(input_str, semantic_manifest_lookup=lookup),
        suggestion_generator=QueryItemSuggestionGenerator(
            input_naming_scheme=ObjectBuilderNamingScheme(),
            input_str=input_str,
            candidate_filters=QueryItemSuggestionGenerator.GROUP_BY_ITEM_CANDIDATE_FILTERS,
        ),
    )

    assert resolution.spec is None
    issue = resolution.issue_set.issues[0]
    assert isinstance(issue, InvalidRoleIssue)
    assert issue.reason is InvalidRoleReason.VALUE_NOT_DECLARED
    assert issue.role == REFUSED_VALUE
    assert issue.suggestions == EXPECTED_SUGGESTIONS
