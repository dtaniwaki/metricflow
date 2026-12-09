from __future__ import annotations

from collections.abc import Mapping
from typing import Optional

import pytest
from _pytest.fixtures import FixtureRequest
from metricflow_semantics.model.semantics.linkable_element import LinkableElementType
from metricflow_semantics.model.semantics.linkable_element_set_base import AnnotatedSpec
from metricflow_semantics.query.group_by_item.filter_spec_resolution.filter_location import WhereFilterLocation
from metricflow_semantics.query.group_by_item.filter_spec_resolution.filter_spec_lookup import (
    FilterSpecResolution,
    FilterSpecResolutionLookUp,
    ResolvedSpecLookUpKey,
)
from metricflow_semantics.query.group_by_item.resolution_path import MetricFlowQueryResolutionPath
from metricflow_semantics.query.issues.issues_base import MetricFlowQueryResolutionIssueSet
from metricflow_semantics.semantic_graph.attribute_resolution.group_by_item_set import GroupByItemSet
from metricflow_semantics.specs.dimension_spec import DimensionSpec
from metricflow_semantics.specs.metric_spec import MetricSpec
from metricflow_semantics.specs.patterns.match_list_pattern import MatchListSpecPattern
from metricflow_semantics.specs.query_spec import MetricFlowQuerySpec
from metricflow_semantics.specs.time_dimension_spec import TimeDimensionSpec
from metricflow_semantics.test_helpers.config_helpers import MetricFlowTestConfiguration
from metricflow_semantics.time.granularity import ExpandedTimeGranularity

from metricflow.protocols.sql_client import SqlClient
from metricflow_semantic_interfaces.call_parameter_sets import DimensionCallParameterSet
from metricflow_semantic_interfaces.implementations.filters.where_filter import (
    PydanticWhereFilter,
    PydanticWhereFilterIntersection,
)
from metricflow_semantic_interfaces.references import DimensionReference, EntityReference
from metricflow_semantic_interfaces.type_enums import DatePart, TimeGranularity
from tests_metricflow.fixtures.manifest_fixtures import MetricFlowEngineTestFixture, SemanticManifestSetup
from tests_metricflow.query_rendering.compare_rendered_query import render_and_check


def _dimension(name: str, links: tuple[str, ...], role: Optional[str]) -> DimensionSpec:
    return DimensionSpec(element_name=name, entity_links=tuple(EntityReference(link) for link in links), role=role)


def _time_dimension(
    name: str,
    links: tuple[str, ...],
    role: Optional[str],
    grain: TimeGranularity = TimeGranularity.DAY,
    date_part: Optional[DatePart] = None,
) -> TimeDimensionSpec:
    return TimeDimensionSpec(
        element_name=name,
        entity_links=tuple(EntityReference(link) for link in links),
        time_granularity=None if date_part is not None else ExpandedTimeGranularity.from_time_granularity(grain),
        date_part=date_part,
        role=role,
    )


def _render(
    request: FixtureRequest,
    mf_test_configuration: MetricFlowTestConfiguration,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
    sql_client: SqlClient,
    query_spec: MetricFlowQuerySpec,
) -> None:
    fixture = mf_engine_test_fixture_mapping[SemanticManifestSetup.ROLE_MANIFEST]
    render_and_check(
        request=request,
        mf_test_configuration=mf_test_configuration,
        dataflow_to_sql_converter=fixture.dataflow_to_sql_converter,
        sql_client=sql_client,
        dataflow_plan_builder=fixture.dataflow_plan_builder,
        query_spec=query_spec,
    )


BOOKINGS = MetricSpec.create(element_name="bookings")


@pytest.mark.sql_engine_snapshot
def test_one_role_in_group_by(  # noqa: D103
    request: FixtureRequest,
    mf_test_configuration: MetricFlowTestConfiguration,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
    sql_client: SqlClient,
) -> None:
    _render(
        request,
        mf_test_configuration,
        mf_engine_test_fixture_mapping,
        sql_client,
        MetricFlowQuerySpec(
            metric_specs=(BOOKINGS,),
            dimension_specs=(_dimension("grade", ("listing",), "cleanliness"),),
        ),
    )


@pytest.mark.sql_engine_snapshot
def test_two_roles_and_the_unroled_dimension_coexist(  # noqa: D103
    request: FixtureRequest,
    mf_test_configuration: MetricFlowTestConfiguration,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
    sql_client: SqlClient,
) -> None:
    _render(
        request,
        mf_test_configuration,
        mf_engine_test_fixture_mapping,
        sql_client,
        MetricFlowQuerySpec(
            metric_specs=(BOOKINGS,),
            dimension_specs=(
                _dimension("grade", ("listing",), "cleanliness"),
                _dimension("grade", ("listing",), "location"),
                _dimension("grade", ("listing",), None),
            ),
        ),
    )


@pytest.mark.sql_engine_snapshot
def test_entity_role_composed_with_key_role(  # noqa: D103
    request: FixtureRequest,
    mf_test_configuration: MetricFlowTestConfiguration,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
    sql_client: SqlClient,
) -> None:
    _render(
        request,
        mf_test_configuration,
        mf_engine_test_fixture_mapping,
        sql_client,
        MetricFlowQuerySpec(
            metric_specs=(BOOKINGS,),
            dimension_specs=(
                _dimension("grade", ("guest",), "cleanliness"),
                _dimension("grade", ("host",), "cleanliness"),
            ),
        ),
    )


@pytest.mark.sql_engine_snapshot
def test_multi_hop_with_role_on_last_hop(  # noqa: D103
    request: FixtureRequest,
    mf_test_configuration: MetricFlowTestConfiguration,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
    sql_client: SqlClient,
) -> None:
    _render(
        request,
        mf_test_configuration,
        mf_engine_test_fixture_mapping,
        sql_client,
        MetricFlowQuerySpec(
            metric_specs=(BOOKINGS,),
            dimension_specs=(_dimension("grade", ("guest", "home_listing"), "location"),),
        ),
    )


@pytest.mark.sql_engine_snapshot
def test_time_dimension_with_role_and_grain(  # noqa: D103
    request: FixtureRequest,
    mf_test_configuration: MetricFlowTestConfiguration,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
    sql_client: SqlClient,
) -> None:
    _render(
        request,
        mf_test_configuration,
        mf_engine_test_fixture_mapping,
        sql_client,
        MetricFlowQuerySpec(
            metric_specs=(BOOKINGS,),
            time_dimension_specs=(_time_dimension("scored_at", ("listing",), "cleanliness", TimeGranularity.MONTH),),
        ),
    )


@pytest.mark.sql_engine_snapshot
def test_time_dimension_with_role_and_date_part(  # noqa: D103
    request: FixtureRequest,
    mf_test_configuration: MetricFlowTestConfiguration,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
    sql_client: SqlClient,
) -> None:
    _render(
        request,
        mf_test_configuration,
        mf_engine_test_fixture_mapping,
        sql_client,
        MetricFlowQuerySpec(
            metric_specs=(BOOKINGS,),
            time_dimension_specs=(
                _time_dimension("scored_at", ("listing",), "cleanliness", TimeGranularity.DAY, DatePart.YEAR),
            ),
        ),
    )


@pytest.mark.sql_engine_snapshot
def test_dimension_only_query_with_only_roles(  # noqa: D103
    request: FixtureRequest,
    mf_test_configuration: MetricFlowTestConfiguration,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
    sql_client: SqlClient,
) -> None:
    _render(
        request,
        mf_test_configuration,
        mf_engine_test_fixture_mapping,
        sql_client,
        MetricFlowQuerySpec(
            dimension_specs=(
                _dimension("grade", ("listing",), "cleanliness"),
                _dimension("grade", ("listing",), "location"),
            ),
        ),
    )


@pytest.mark.sql_engine_snapshot
def test_two_metrics_with_the_same_role(  # noqa: D103
    request: FixtureRequest,
    mf_test_configuration: MetricFlowTestConfiguration,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
    sql_client: SqlClient,
) -> None:
    _render(
        request,
        mf_test_configuration,
        mf_engine_test_fixture_mapping,
        sql_client,
        MetricFlowQuerySpec(
            metric_specs=(
                BOOKINGS,
                MetricSpec.create(element_name="views"),
            ),
            dimension_specs=(_dimension("grade", ("listing",), "cleanliness"),),
        ),
    )


@pytest.mark.sql_engine_snapshot
def test_role_in_where_filter(  # noqa: D103
    request: FixtureRequest,
    mf_test_configuration: MetricFlowTestConfiguration,
    mf_engine_test_fixture_mapping: Mapping[SemanticManifestSetup, MetricFlowEngineTestFixture],
    sql_client: SqlClient,
) -> None:
    role = "cleanliness"
    annotated_spec = AnnotatedSpec.create(
        element_type=LinkableElementType.DIMENSION,
        element_name="grade",
        properties=(),
        origin_model_ids=(),
        derived_from_semantic_models=(),
        entity_links=(EntityReference("listing"),),
        metric_subquery_entity_links=None,
        time_grain=None,
        date_part=None,
        role=role,
        role_key="score_kind",
    )
    filter_intersection = PydanticWhereFilterIntersection(
        where_filters=[
            PydanticWhereFilter(where_sql_template=f"{{{{ Dimension('listing__grade', role='{role}') }}}} = 'A'")
        ]
    )
    lookup_key = ResolvedSpecLookUpKey(
        filter_location=WhereFilterLocation.for_query((BOOKINGS.reference,)),
        call_parameter_set=DimensionCallParameterSet(
            entity_path=(EntityReference("listing"),),
            dimension_reference=DimensionReference("grade"),
            role=role,
        ),
    )
    lookup = FilterSpecResolutionLookUp(
        spec_resolutions=(
            FilterSpecResolution(
                lookup_key=lookup_key,
                where_filter_intersection=filter_intersection,
                resolved_group_by_item_set=GroupByItemSet.create(annotated_spec),
                spec_pattern=MatchListSpecPattern.create((annotated_spec.spec,)),
                issue_set=MetricFlowQueryResolutionIssueSet.empty_instance(),
                filter_location_path=MetricFlowQueryResolutionPath.empty_instance(),
                object_builder_str=f"Dimension('listing__grade', role='{role}')",
            ),
        ),
        non_parsable_resolutions=(),
    )
    _render(
        request,
        mf_test_configuration,
        mf_engine_test_fixture_mapping,
        sql_client,
        MetricFlowQuerySpec(
            metric_specs=(BOOKINGS,),
            dimension_specs=(_dimension("grade", ("listing",), role),),
            filter_intersection=filter_intersection,
            filter_spec_resolution_lookup=lookup,
        ),
    )
