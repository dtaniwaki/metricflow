from __future__ import annotations

import pytest
from metricflow_semantics.aggregation_properties import AggregationState
from metricflow_semantics.model.linkable_element_property import GroupByItemProperty
from metricflow_semantics.model.semantics.linkable_element import LinkableElementType
from metricflow_semantics.model.semantics.linkable_element_set_base import AnnotatedSpec
from metricflow_semantics.naming.dunder_scheme import DunderNamingScheme
from metricflow_semantics.specs.dimension_spec import DimensionSpec
from metricflow_semantics.specs.dunder_column_association_resolver import DunderColumnAssociationResolver
from metricflow_semantics.specs.entity_spec import EntitySpec
from metricflow_semantics.specs.group_by_metric_spec import GroupByMetricSpec
from metricflow_semantics.specs.patterns.entity_link_pattern import (
    EntityLinkPattern,
    ParameterSetField,
    SpecPatternParameterSet,
)
from metricflow_semantics.specs.time_dimension_spec import TimeDimensionSpec
from metricflow_semantics.sql.sql_exprs import SqlWindowFunction
from metricflow_semantics.time.granularity import ExpandedTimeGranularity

from metricflow_semantic_interfaces.errors import InvalidQuerySyntax
from metricflow_semantic_interfaces.references import EntityReference
from metricflow_semantic_interfaces.type_enums import TimeGranularity
from metricflow_semantic_interfaces.type_enums.date_part import DatePart

MONTH = ExpandedTimeGranularity.from_time_granularity(TimeGranularity.MONTH)
DAY = ExpandedTimeGranularity.from_time_granularity(TimeGranularity.DAY)
LISTING = EntityReference("listing")
HOST = EntityReference("host")


def _dimension(role: str | None = "cleanliness") -> DimensionSpec:
    return DimensionSpec(element_name="score", entity_links=(LISTING, HOST), role=role)


def _time_dimension(role: str | None = "cleanliness") -> TimeDimensionSpec:
    return TimeDimensionSpec(
        element_name="scored_at",
        entity_links=(LISTING, HOST),
        time_granularity=MONTH,
        aggregation_state=AggregationState.COMPLETE,
        window_functions=(SqlWindowFunction.FIRST_VALUE,),
        role=role,
    )


def test_role_is_part_of_identity() -> None:  # noqa: D103
    assert _dimension("a") == _dimension("a")
    assert hash(_dimension("a")) == hash(_dimension("a"))
    assert _dimension("a") != _dimension("b")
    assert _dimension("a") != _dimension(None)
    assert _time_dimension("a") != _time_dimension(None)
    assert _time_dimension("a").comparison_key() != _time_dimension(None).comparison_key()
    assert _time_dimension("a").comparison_key() == _time_dimension("a").comparison_key()


@pytest.mark.parametrize("make_spec", [_dimension, _time_dimension])
@pytest.mark.parametrize("role", ["a__b", "_a", "a_", "A", "", "a\n"])
def test_invalid_role_rejected(make_spec, role: str) -> None:  # type: ignore[no-untyped-def]  # noqa: D103
    with pytest.raises(InvalidQuerySyntax, match="is invalid"):
        make_spec(role)


@pytest.mark.parametrize("make_spec", [_dimension, _time_dimension])
@pytest.mark.parametrize("role", ["cleanliness", "role_3", "3", None])
def test_valid_role_accepted(make_spec, role: str | None) -> None:  # type: ignore[no-untyped-def]  # noqa: D103
    assert make_spec(role).role == role


def test_role_defaults_to_none() -> None:  # noqa: D103
    assert DimensionSpec(element_name="score", entity_links=()).role is None
    assert EntitySpec.create_from_element_name("listing").role is None


def test_dunder_name_with_role() -> None:  # noqa: D103
    assert _dimension().dunder_name == "listing__host__score___cleanliness"
    assert _dimension(None).dunder_name == "listing__host__score"
    assert _time_dimension().dunder_name == "listing__host__scored_at__month___cleanliness"
    assert _time_dimension().with_grain(DAY).dunder_name == "listing__host__scored_at__day___cleanliness"
    date_part_spec = TimeDimensionSpec(
        element_name="scored_at", entity_links=(LISTING,), date_part=DatePart.YEAR, role="cleanliness"
    )
    assert date_part_spec.dunder_name == "listing__scored_at__extract_year___cleanliness"


def test_role_name_does_not_collide_with_a_longer_entity_path() -> None:  # noqa: D103
    roled = DimensionSpec(element_name="country", entity_links=(LISTING,), role="city")
    two_hops = DimensionSpec(element_name="city", entity_links=(LISTING, EntityReference("country")))
    assert roled.dunder_name == "listing__country___city"
    assert roled.dunder_name != two_hops.dunder_name


def test_column_names_with_role() -> None:  # noqa: D103
    resolver = DunderColumnAssociationResolver()
    assert resolver.resolve_spec(_dimension()).column_name == "listing__host__score___cleanliness"
    assert (
        resolver.resolve_spec(_time_dimension()).column_name
        == "listing__host__scored_at__month___cleanliness__complete__first_value"
    )
    assert (
        resolver.resolve_spec(_time_dimension(None)).column_name
        == "listing__host__scored_at__month__complete__first_value"
    )


@pytest.mark.parametrize("make_spec", [_dimension, _time_dimension])
def test_rebuilding_methods_preserve_role(make_spec) -> None:  # type: ignore[no-untyped-def]  # noqa: D103
    spec = make_spec()
    assert spec.without_first_entity_link.role == "cleanliness"
    assert spec.without_entity_links.role == "cleanliness"
    assert spec.with_entity_prefix(EntityReference("x")).role == "cleanliness"
    assert spec.with_alias("a").role == "cleanliness"
    assert DimensionSpec.from_linkable(spec).role == "cleanliness"
    assert spec.with_role("other").role == "other"
    assert spec.without_role().role is None
    assert spec.without_role() == make_spec(None)
    assert spec.with_role("other") == make_spec("other")


def test_time_dimension_rebuilding_methods_preserve_role() -> None:  # noqa: D103
    spec = _time_dimension()
    assert spec.with_grain(DAY).role == "cleanliness"
    assert spec.with_base_grain().role == "cleanliness"
    assert TimeDimensionSpec.with_base_grains([spec])[0].role == "cleanliness"
    assert spec.with_aggregation_state(AggregationState.PARTIAL).role == "cleanliness"
    assert spec.with_window_functions(()).role == "cleanliness"


def test_entity_and_group_by_metric_specs_have_no_role() -> None:  # noqa: D103
    group_by_metric_spec = GroupByMetricSpec(
        element_name="m", entity_links=(LISTING,), metric_subquery_entity_links=(LISTING,)
    )
    assert EntitySpec.create_from_element_name("listing").role is None
    assert group_by_metric_spec.role is None
    assert not hasattr(EntitySpec.create_from_element_name("listing"), "with_role")
    assert not hasattr(group_by_metric_spec, "with_role")


def test_naming_scheme_returns_none_for_role() -> None:  # noqa: D103
    scheme = DunderNamingScheme()
    assert scheme.input_str(_dimension(None)) == "listing__host__score"
    assert scheme.input_str(_dimension()) is None
    assert scheme.input_str(_time_dimension()) is None
    assert scheme.input_str(_time_dimension(None)) == "listing__host__scored_at__month"


def _pattern(role: str | None) -> EntityLinkPattern:
    return EntityLinkPattern(
        SpecPatternParameterSet.from_parameters(
            fields_to_compare=(ParameterSetField.ELEMENT_NAME, ParameterSetField.ENTITY_LINKS),
            element_name="score",
            entity_links=(LISTING, HOST),
            role=role,
        )
    )


def test_pattern_role_matching() -> None:  # noqa: D103
    unroled = _dimension(None)
    cleanliness = _dimension("cleanliness")
    accuracy = _dimension("accuracy")
    candidates = (unroled, cleanliness, accuracy)

    assert _pattern(None).match(candidates) == [unroled]
    assert _pattern("cleanliness").match(candidates) == [cleanliness]
    assert _pattern("missing").match(candidates) == []


def test_pattern_without_role() -> None:  # noqa: D103
    pattern = _pattern("cleanliness")
    assert pattern.role == "cleanliness"
    assert pattern.without_role().role is None
    assert pattern.without_role() == _pattern(None)
    assert pattern.without_role().without_role() == _pattern(None)
    assert pattern.without_role().match((_dimension("cleanliness"), _dimension(None))) == [_dimension(None)]


def _annotated(role: str | None, role_key: str | None) -> AnnotatedSpec:
    return AnnotatedSpec.create(
        element_type=LinkableElementType.DIMENSION,
        element_name="score",
        properties=(GroupByItemProperty.LOCAL,),
        origin_model_ids=(),
        derived_from_semantic_models=(),
        entity_links=(LISTING,),
        metric_subquery_entity_links=None,
        time_grain=None,
        date_part=None,
        role=role,
        role_key=role_key,
    )


def test_annotated_spec_role() -> None:  # noqa: D103
    annotated = _annotated("cleanliness", "kind")
    assert annotated.spec == DimensionSpec(element_name="score", entity_links=(LISTING,), role="cleanliness")
    assert annotated.merge(annotated).role == "cleanliness"
    assert annotated.merge(annotated).role_key == "kind"
    with pytest.raises(RuntimeError, match="incompatible fields"):
        annotated.merge(_annotated(None, "kind"))
    with pytest.raises(RuntimeError, match="incompatible fields"):
        annotated.merge(_annotated("cleanliness", "other_kind"))
