from __future__ import annotations

from typing import Optional

import pytest
from metricflow_semantics.errors.error_classes import InvalidQuerySyntax as MetricFlowInvalidQuerySyntax
from metricflow_semantics.model.semantic_manifest_lookup import SemanticManifestLookup
from metricflow_semantics.naming.object_builder_scheme import ObjectBuilderNamingScheme
from metricflow_semantics.specs.dimension_spec import DimensionSpec
from metricflow_semantics.specs.patterns.entity_link_pattern import EntityLinkPattern
from metricflow_semantics.specs.query_param_implementations import DimensionOrEntityParameter, TimeDimensionParameter
from metricflow_semantics.specs.time_dimension_spec import TimeDimensionSpec
from metricflow_semantics.time.granularity import ExpandedTimeGranularity

from metricflow_semantic_interfaces.errors import InvalidQuerySyntax
from metricflow_semantic_interfaces.references import EntityReference
from metricflow_semantic_interfaces.type_enums import TimeGranularity
from metricflow_semantic_interfaces.type_enums.date_part import DatePart

LISTING = EntityReference("listing")
MONTH = ExpandedTimeGranularity.from_time_granularity(TimeGranularity.MONTH)

PLAIN_DIMENSION = DimensionSpec(element_name="grade", entity_links=(LISTING,))
ROLE_DIMENSION = DimensionSpec(element_name="grade", entity_links=(LISTING,), role="cleanliness")
OTHER_ROLE_DIMENSION = DimensionSpec(element_name="grade", entity_links=(LISTING,), role="comfort")
PLAIN_TIME_DIMENSION = TimeDimensionSpec(element_name="scored_at", entity_links=(LISTING,), time_granularity=MONTH)
ROLE_TIME_DIMENSION = TimeDimensionSpec(
    element_name="scored_at", entity_links=(LISTING,), time_granularity=MONTH, role="cleanliness"
)
CANDIDATES = (
    PLAIN_DIMENSION,
    ROLE_DIMENSION,
    OTHER_ROLE_DIMENSION,
    PLAIN_TIME_DIMENSION,
    ROLE_TIME_DIMENSION,
)


@pytest.fixture(scope="session")
def scheme() -> ObjectBuilderNamingScheme:  # noqa: D103
    return ObjectBuilderNamingScheme()


@pytest.mark.parametrize(
    ("input_str", "expected"),
    [
        ("Dimension('listing__grade', role='cleanliness')", (ROLE_DIMENSION,)),
        ("Dimension('listing__grade', role='comfort')", (OTHER_ROLE_DIMENSION,)),
        ("Dimension('listing__grade')", (PLAIN_DIMENSION,)),
        ("TimeDimension('listing__scored_at', 'month', role='cleanliness')", (ROLE_TIME_DIMENSION,)),
        ("Dimension('listing__scored_at', role='cleanliness').grain('month')", (ROLE_TIME_DIMENSION,)),
        ("TimeDimension('listing__scored_at', 'month')", (PLAIN_TIME_DIMENSION,)),
    ],
)
def test_object_builder_with_role_makes_role_pattern(  # noqa: D103
    scheme: ObjectBuilderNamingScheme,
    simple_semantic_manifest_lookup: SemanticManifestLookup,
    input_str: str,
    expected: tuple,
) -> None:
    pattern = scheme.spec_pattern(input_str, semantic_manifest_lookup=simple_semantic_manifest_lookup)
    assert tuple(pattern.match(CANDIDATES)) == expected


def test_role_pattern_compares_role_field(  # noqa: D103
    scheme: ObjectBuilderNamingScheme, simple_semantic_manifest_lookup: SemanticManifestLookup
) -> None:
    with_role = scheme.spec_pattern(
        "Dimension('listing__grade', role='cleanliness')", semantic_manifest_lookup=simple_semantic_manifest_lookup
    )
    without_role = scheme.spec_pattern(
        "Dimension('listing__grade')", semantic_manifest_lookup=simple_semantic_manifest_lookup
    )
    assert isinstance(with_role, EntityLinkPattern) and isinstance(without_role, EntityLinkPattern)
    assert with_role.role == "cleanliness"
    assert without_role.role is None


@pytest.mark.parametrize(
    ("input_str", "expected_reason"),
    [
        ("Entity('listing', role='cleanliness')", "`role` is not supported for Entity(...)"),
        ("Metric('bookings', group_by=['listing'], role='cleanliness')", "`role` is not supported for Metric(...)"),
        ("Dimension('listing__grade', role='Bad')", "is invalid"),
        ("Dimension('listing__grade', role='a b')", "is invalid"),
        ("Dimension('listing__grade', role='a__b')", "is invalid"),
        ("TimeDimension('listing__scored_at', 'month', role='a-b')", "is invalid"),
    ],
)
def test_object_builder_rejects_invalid_role_usage(  # noqa: D103
    scheme: ObjectBuilderNamingScheme,
    simple_semantic_manifest_lookup: SemanticManifestLookup,
    input_str: str,
    expected_reason: str,
) -> None:
    with pytest.raises(MetricFlowInvalidQuerySyntax) as exc_info:
        scheme.spec_pattern(input_str, semantic_manifest_lookup=simple_semantic_manifest_lookup)
    assert expected_reason in str(exc_info.value)


@pytest.mark.parametrize("spec", [ROLE_DIMENSION, ROLE_TIME_DIMENSION, PLAIN_DIMENSION, PLAIN_TIME_DIMENSION])
def test_input_str_round_trips_role(  # noqa: D103
    scheme: ObjectBuilderNamingScheme, simple_semantic_manifest_lookup: SemanticManifestLookup, spec: DimensionSpec
) -> None:
    input_str = scheme.input_str(spec)
    assert input_str is not None
    assert (spec.role is not None) == ("role=" in input_str)
    assert tuple(scheme.spec_pattern(input_str, simple_semantic_manifest_lookup).match(CANDIDATES)) == (spec,)


def test_dimension_parameter_role_goes_into_pattern(  # noqa: D103
    simple_semantic_manifest_lookup: SemanticManifestLookup,
) -> None:
    resolver_input = DimensionOrEntityParameter("listing__grade", role="cleanliness").query_resolver_input(
        simple_semantic_manifest_lookup
    )
    pattern = resolver_input.spec_pattern
    assert isinstance(pattern, EntityLinkPattern)
    assert pattern.parameter_set.role == "cleanliness"
    assert tuple(pattern.match(CANDIDATES)) == (ROLE_DIMENSION,)

    plain = DimensionOrEntityParameter("listing__grade").query_resolver_input(simple_semantic_manifest_lookup)
    assert tuple(plain.spec_pattern.match(CANDIDATES)) == (PLAIN_DIMENSION,)


def test_time_dimension_parameter_role_goes_into_pattern(  # noqa: D103
    simple_semantic_manifest_lookup: SemanticManifestLookup,
) -> None:
    resolver_input = TimeDimensionParameter(
        "listing__scored_at", grain="month", role="cleanliness"
    ).query_resolver_input(simple_semantic_manifest_lookup)
    pattern = resolver_input.spec_pattern
    assert isinstance(pattern, EntityLinkPattern)
    assert pattern.parameter_set.role == "cleanliness"
    assert tuple(pattern.match(CANDIDATES)) == (ROLE_TIME_DIMENSION,)


def test_parameter_with_alias_keeps_role() -> None:  # noqa: D103
    assert DimensionOrEntityParameter("listing__grade", role="cleanliness").with_alias("x").role == "cleanliness"
    assert TimeDimensionParameter("listing__scored_at", role="cleanliness").with_alias("x").role == "cleanliness"


@pytest.mark.parametrize("role", ["Bad", "a b", "", "a-b", "a__b", "_a", "a_"])
def test_parameters_reject_invalid_role(role: str) -> None:  # noqa: D103
    with pytest.raises(InvalidQuerySyntax):
        DimensionOrEntityParameter("listing__grade", role=role)
    with pytest.raises(InvalidQuerySyntax):
        TimeDimensionParameter("listing__scored_at", role=role)


@pytest.mark.parametrize("role", [None, "cleanliness"])
def test_input_str_round_trips_time_dimension_with_date_part(  # noqa: D103
    scheme: ObjectBuilderNamingScheme, simple_semantic_manifest_lookup: SemanticManifestLookup, role: Optional[str]
) -> None:
    spec = TimeDimensionSpec(
        element_name="scored_at",
        entity_links=(LISTING,),
        date_part=DatePart.YEAR,
        role=role,
    )
    other_role_spec = TimeDimensionSpec(
        element_name="scored_at",
        entity_links=(LISTING,),
        date_part=DatePart.YEAR,
        role="comfort",
    )
    input_str = scheme.input_str(spec)
    assert input_str is not None
    pattern = scheme.spec_pattern(input_str, simple_semantic_manifest_lookup)
    assert tuple(pattern.match(tuple(dict.fromkeys((spec, other_role_spec, spec.without_role()))))) == (spec,)
