"""Tests various where filter parsing conditions.

WhereFilter parsing operations can be fairly complex, as they must be able to accept input that is
either a bare string filter expression or some partially or fully deserialized filter object type.

In addition, due to the migration from WhereFilter to WhereFilterIntersection types, this tests the
various conversion operations we will need to perform on semantic manifests defined out in the world.

This module tests the various combinations we might encounter in the wild, with a particular focus
on inputs to parse_obj or parse_raw, as that is what the pydantic models will generally encounter.
"""
from __future__ import annotations

from typing import Tuple, Union

import pytest

from metricflow_semantic_interfaces.call_parameter_sets import (
    DimensionCallParameterSet,
    EntityCallParameterSet,
    JinjaCallParameterSets,
    MetricCallParameterSet,
    ParseJinjaObjectException,
    TimeDimensionCallParameterSet,
)
from metricflow_semantic_interfaces.errors import InvalidQuerySyntax
from metricflow_semantic_interfaces.implementations.base import HashableBaseModel
from metricflow_semantic_interfaces.implementations.filters.where_filter import (
    PydanticWhereFilter,
    PydanticWhereFilterIntersection,
)
from metricflow_semantic_interfaces.parsing.text_input.ti_description import (
    ObjectBuilderItemDescription,
    QueryItemType,
)
from metricflow_semantic_interfaces.parsing.where_filter.jinja_object_parser import (
    JinjaObjectParser,
    QueryItemLocation,
)
from metricflow_semantic_interfaces.references import (
    DimensionReference,
    EntityReference,
    LinkableElementReference,
    MetricReference,
    TimeDimensionReference,
)
from metricflow_semantic_interfaces.type_enums import DatePart, TimeGranularity

__BOOLEAN_EXPRESSION__ = "1 > 0"


class ModelWithWhereFilter(HashableBaseModel):
    """Defines a test model to allow for evaluation of different parsing modes for where filter expressions."""

    where_filter: PydanticWhereFilter


class ModelWithWhereFilterIntersection(HashableBaseModel):
    """Defines a test model to allow for evaluation of different parsing modes for where filter intersections.

    This has the same schema, apart from the filter type, as the ModelWithWhereFilter in order to allow for
    testing conversion from a WhereFilter to a WhereFilterIntersection.
    """

    where_filter: PydanticWhereFilterIntersection


def test_partially_deserialized_object_string_parsing() -> None:
    """Tests parsing a where filter specified as a string within partially deserialized json object."""
    obj = {"where_filter": __BOOLEAN_EXPRESSION__}

    parsed_model = ModelWithWhereFilter.parse_obj(obj)

    assert parsed_model.where_filter == PydanticWhereFilter(where_sql_template=__BOOLEAN_EXPRESSION__)


def test_partially_deserialized_object_parsing() -> None:
    """Tests parsing a where filter that was serialized and then json decoded, but not fully parsed."""
    obj = {"where_filter": {"where_sql_template": __BOOLEAN_EXPRESSION__}}

    parsed_model = ModelWithWhereFilter.parse_obj(obj)

    assert parsed_model.where_filter == PydanticWhereFilter(where_sql_template=__BOOLEAN_EXPRESSION__)


def test_injected_object_parsing() -> None:
    """Tests parsing where, for some reason, a PydanticWhereFilter has been injected into the object.

    This covers the (hopefully vanishingly rare) cases where some raw validator in a pydantic implementation
    is updating the input object to convert something to a PydanticWhereFilter.
    """
    obj = {"where_filter": PydanticWhereFilter(where_sql_template=__BOOLEAN_EXPRESSION__)}

    parsed_model = ModelWithWhereFilter.parse_obj(obj)

    assert parsed_model.where_filter == PydanticWhereFilter(where_sql_template=__BOOLEAN_EXPRESSION__)


def test_serialize_deserialize_operations() -> None:
    """Tests serializing and deserializing an object with a WhereFilter.

    This should cover the most common scenarios, where we need to parse a serialized SemanticManifest.
    """
    base_obj = ModelWithWhereFilter(where_filter=PydanticWhereFilter(where_sql_template=__BOOLEAN_EXPRESSION__))

    serialized = base_obj.json()
    deserialized = ModelWithWhereFilter.parse_raw(serialized)

    assert deserialized == base_obj


def test_conversion_from_partially_deserialized_where_filter_string() -> None:
    """Tests converting a partially deserialized ModelWithWhereFilter into a ModelWithWhereFilterIntersection.

    This covers the case where the input is still a bare string, such as might happen in a raw YAML read.
    """
    obj = {"where_filter": __BOOLEAN_EXPRESSION__}
    expected_conversion_output = PydanticWhereFilterIntersection(
        where_filters=[PydanticWhereFilter(where_sql_template=__BOOLEAN_EXPRESSION__)]
    )

    parsed_model = ModelWithWhereFilterIntersection.parse_obj(obj)

    assert parsed_model.where_filter == expected_conversion_output


def test_conversion_from_partially_deserialized_where_filter_object() -> None:
    """Tests converting a partially deserialized WhereFilter into a WhereFilterIntersection."""
    obj = {"where_filter": {"where_sql_template": __BOOLEAN_EXPRESSION__}}
    expected_conversion_output = PydanticWhereFilterIntersection(
        where_filters=[PydanticWhereFilter(where_sql_template=__BOOLEAN_EXPRESSION__)]
    )

    parsed_model = ModelWithWhereFilterIntersection.parse_obj(obj)

    assert parsed_model.where_filter == expected_conversion_output


def test_conversion_from_injected_where_filter_object() -> None:
    """Tests conversion from a PydanticWhereFilter instance, such as one inserted via a raw validator."""
    obj = {"where_filter": PydanticWhereFilter(where_sql_template=__BOOLEAN_EXPRESSION__)}
    expected_conversion_output = PydanticWhereFilterIntersection(
        where_filters=[PydanticWhereFilter(where_sql_template=__BOOLEAN_EXPRESSION__)]
    )

    parsed_model = ModelWithWhereFilterIntersection.parse_obj(obj)

    assert parsed_model.where_filter == expected_conversion_output


def test_where_filter_intersection_from_partially_deserialized_list_of_strings() -> None:
    """Tests parsing a PydanticWhereFilterIntersection when the input is a list of strings.

    This simulates handling YAML input, which may be a list or other sequence of filters.
    """
    obj = {"where_filter": [__BOOLEAN_EXPRESSION__, "0 < 1"]}
    expected_parsed_output = PydanticWhereFilterIntersection(
        where_filters=[
            PydanticWhereFilter(where_sql_template=__BOOLEAN_EXPRESSION__),
            PydanticWhereFilter(where_sql_template="0 < 1"),
        ]
    )

    parsed_model = ModelWithWhereFilterIntersection.parse_obj(obj)

    assert parsed_model.where_filter == expected_parsed_output


@pytest.mark.parametrize(
    "where",
    [
        "{{ TimeDimension('metric_time', 'YEAR', [], None, 'YEAR') }} > '2023-01-01'",
        "{{ TimeDimension(time_dimension_name='metric_time', time_granularity_name='YEAR', date_part_name='YEAR') }}"
        + "> '2023-01-01'",
    ],
)
def test_time_dimension_date_part(where: str) -> None:  # noqa
    param_sets = JinjaObjectParser.parse_call_parameter_sets(
        where, custom_granularity_names=(), query_item_location=QueryItemLocation.NON_ORDER_BY
    )
    assert len(param_sets.time_dimension_call_parameter_sets) == 1
    assert param_sets.time_dimension_call_parameter_sets[0].date_part == DatePart.YEAR


def test_dimension_date_part() -> None:  # noqa
    where = "{{ Dimension('metric_time').grain('DAY').date_part('YEAR') }} > '2023-01-01'"
    param_sets = JinjaObjectParser.parse_call_parameter_sets(
        where, custom_granularity_names=(), query_item_location=QueryItemLocation.NON_ORDER_BY
    )
    assert len(param_sets.time_dimension_call_parameter_sets) == 1
    assert param_sets.time_dimension_call_parameter_sets[0].date_part == DatePart.YEAR


@pytest.mark.parametrize(
    "where_and_expected_call_params",
    [
        (
            "{{ TimeDimension('metric_time__week') }} > '2023-01-01'",
            TimeDimensionCallParameterSet(
                time_dimension_reference=TimeDimensionReference("metric_time"),
                entity_path=(),
                time_granularity_name=TimeGranularity.WEEK.value,
            ),
        ),
        (
            "{{ TimeDimension('metric_time', time_granularity_name='week') }} > '2023-01-01'",
            TimeDimensionCallParameterSet(
                time_dimension_reference=TimeDimensionReference("metric_time"),
                entity_path=(),
                time_granularity_name=TimeGranularity.WEEK.value,
            ),
        ),
        (
            "{{ TimeDimension('metric_time__martian_week') }} > '2023-01-01'",
            TimeDimensionCallParameterSet(
                time_dimension_reference=TimeDimensionReference("metric_time"),
                entity_path=(),
                time_granularity_name="martian_week",
            ),
        ),
        (
            "{{ TimeDimension('metric_time', time_granularity_name='martian_week') }} > '2023-01-01'",
            TimeDimensionCallParameterSet(
                time_dimension_reference=TimeDimensionReference("metric_time"),
                entity_path=(),
                time_granularity_name="martian_week",
            ),
        ),
    ],
)
def test_time_dimension_grain(  # noqa
    where_and_expected_call_params: Tuple[str, Union[TimeDimensionCallParameterSet, DimensionCallParameterSet]],
) -> None:
    where, expected_call_params = where_and_expected_call_params
    param_sets = JinjaObjectParser.parse_call_parameter_sets(
        where, custom_granularity_names=("martian_week",), query_item_location=QueryItemLocation.NON_ORDER_BY
    )
    assert len(param_sets.time_dimension_call_parameter_sets) == 1
    assert param_sets.time_dimension_call_parameter_sets[0] == expected_call_params


def test_entity_without_primary_entity_prefix() -> None:  # noqa
    where = "{{ Entity('non_primary_entity') }} = '1'"
    param_sets = JinjaObjectParser.parse_call_parameter_sets(
        where, custom_granularity_names=(), query_item_location=QueryItemLocation.NON_ORDER_BY
    )
    assert len(param_sets.entity_call_parameter_sets) == 1
    assert param_sets.entity_call_parameter_sets[0] == EntityCallParameterSet(
        entity_path=(),
        entity_reference=EntityReference(element_name="non_primary_entity"),
    )


def test_entity() -> None:  # noqa
    where = "{{ Entity('entity_1__entity_2', entity_path=['entity_0']) }} = '1'"
    param_sets = JinjaObjectParser.parse_call_parameter_sets(
        where, custom_granularity_names=(), query_item_location=QueryItemLocation.NON_ORDER_BY
    )
    assert len(param_sets.entity_call_parameter_sets) == 1
    assert param_sets.entity_call_parameter_sets[0] == EntityCallParameterSet(
        entity_path=(
            EntityReference(element_name="entity_0"),
            EntityReference(element_name="entity_1"),
        ),
        entity_reference=EntityReference(element_name="entity_2"),
    )


def test_metric() -> None:  # noqa
    where = "{{ Metric('metric', group_by=['dimension']) }} = 10"
    param_sets = JinjaObjectParser.parse_call_parameter_sets(
        where, custom_granularity_names=(), query_item_location=QueryItemLocation.NON_ORDER_BY
    )
    assert len(param_sets.metric_call_parameter_sets) == 1
    assert param_sets.metric_call_parameter_sets[0] == MetricCallParameterSet(
        group_by=(LinkableElementReference(element_name="dimension"),),
        metric_reference=MetricReference(element_name="metric"),
    )

    # Without kwarg syntax
    where = "{{ Metric('metric', ['dimension']) }} = 10"
    param_sets = JinjaObjectParser.parse_call_parameter_sets(
        where, custom_granularity_names=(), query_item_location=QueryItemLocation.NON_ORDER_BY
    )
    assert len(param_sets.metric_call_parameter_sets) == 1
    assert param_sets.metric_call_parameter_sets[0] == MetricCallParameterSet(
        group_by=(LinkableElementReference(element_name="dimension"),),
        metric_reference=MetricReference(element_name="metric"),
    )


def test_order_by_params() -> None:  # noqa
    input_str = "{{ Metric('metric').descending(True) }} = 10"
    param_sets = JinjaObjectParser.parse_call_parameter_sets(
        input_str, custom_granularity_names=(), query_item_location=QueryItemLocation.ORDER_BY
    )
    assert len(param_sets.metric_call_parameter_sets) == 1
    assert param_sets.metric_call_parameter_sets[0] == MetricCallParameterSet(
        metric_reference=MetricReference(element_name="metric"), descending=True
    )

    input_str = "{{ Dimension('entity__stuff').descending(True) }} = 10"
    param_sets = JinjaObjectParser.parse_call_parameter_sets(
        input_str, custom_granularity_names=(), query_item_location=QueryItemLocation.ORDER_BY
    )
    assert len(param_sets.dimension_call_parameter_sets) == 1
    assert param_sets.dimension_call_parameter_sets[0] == DimensionCallParameterSet(
        dimension_reference=DimensionReference(element_name="stuff"),
        entity_path=(EntityReference(element_name="entity"),),
        descending=True,
    )

    input_str = "{{ TimeDimension('entity__time_stuff').descending(True) }} = 10"
    param_sets = JinjaObjectParser.parse_call_parameter_sets(
        input_str, custom_granularity_names=(), query_item_location=QueryItemLocation.ORDER_BY
    )
    assert len(param_sets.time_dimension_call_parameter_sets) == 1
    assert param_sets.time_dimension_call_parameter_sets[0] == TimeDimensionCallParameterSet(
        time_dimension_reference=TimeDimensionReference(element_name="time_stuff"),
        entity_path=(EntityReference(element_name="entity"),),
        descending=True,
    )


def _parse_non_order_by(where: str) -> JinjaCallParameterSets:
    return JinjaObjectParser.parse_call_parameter_sets(
        where, custom_granularity_names=(), query_item_location=QueryItemLocation.NON_ORDER_BY
    )


def test_dimension_with_role() -> None:  # noqa: D103
    param_sets = _parse_non_order_by("{{ Dimension('listing__grade', role='cleanliness') }} = 'a'")
    assert param_sets.dimension_call_parameter_sets == (
        DimensionCallParameterSet(
            entity_path=(EntityReference("listing"),),
            dimension_reference=DimensionReference("grade"),
            role="cleanliness",
        ),
    )


def test_time_dimension_with_role() -> None:  # noqa: D103
    param_sets = _parse_non_order_by("{{ TimeDimension('listing__scored_at', 'month', role='cleanliness') }} > 1")
    assert param_sets.time_dimension_call_parameter_sets == (
        TimeDimensionCallParameterSet(
            entity_path=(EntityReference("listing"),),
            time_dimension_reference=TimeDimensionReference("scored_at"),
            time_granularity_name="month",
            role="cleanliness",
        ),
    )


@pytest.mark.parametrize(
    "where",
    [
        "{{ Dimension('listing__scored_at', role='cleanliness').grain('month') }} > 1",
        "{{ Dimension('listing__scored_at', role='cleanliness').grain('month').date_part('year') }} > 1",
        "{{ Dimension('listing__scored_at', role='cleanliness').date_part('year') }} > 1",
    ],
)
def test_dimension_with_role_and_grain_or_date_part(where: str) -> None:  # noqa: D103
    param_sets = _parse_non_order_by(where)
    assert len(param_sets.time_dimension_call_parameter_sets) == 1
    assert param_sets.time_dimension_call_parameter_sets[0].role == "cleanliness"


def test_role_does_not_leak_to_items_without_it() -> None:  # noqa: D103
    param_sets = _parse_non_order_by(
        "{{ Dimension('listing__grade') }} = {{ Dimension('listing__grade', role='cleanliness') }}"
    )
    assert tuple(p.role for p in param_sets.dimension_call_parameter_sets) == (None, "cleanliness")


def test_dimensions_differing_only_by_role_are_not_deduplicated() -> None:  # noqa: D103
    param_sets = _parse_non_order_by(
        "{{ Dimension('listing__grade', role='cleanliness') }} = {{ Dimension('listing__grade', role='comfort') }}"
        " and {{ Dimension('listing__grade', role='cleanliness') }} = 'a'"
    )
    assert tuple(p.role for p in param_sets.dimension_call_parameter_sets) == ("cleanliness", "comfort")


@pytest.mark.parametrize(
    "where",
    [
        "{{ Entity('listing', role='cleanliness') }}",
        "{{ Metric('bookings', group_by=['listing'], role='cleanliness') }}",
    ],
)
def test_role_is_rejected_for_entity_and_metric(where: str) -> None:  # noqa: D103
    with pytest.raises(ParseJinjaObjectException) as exc_info:
        _parse_non_order_by(where)
    cause = exc_info.value.__cause__
    assert isinstance(cause, InvalidQuerySyntax)
    assert "`role` is not supported" in str(cause)


@pytest.mark.parametrize(
    "role", ["Clean", "clean-liness", "clean liness", "", "clean.x", "é", "a__b", "_a", "a_", "a\n"]
)
@pytest.mark.parametrize(
    "template",
    [
        "{{ Dimension('listing__grade', role=%r) }}",
        "{{ TimeDimension('listing__scored_at', 'month', role=%r) }}",
    ],
)
def test_invalid_role_value_is_rejected(template: str, role: str) -> None:  # noqa: D103
    with pytest.raises(ParseJinjaObjectException) as exc_info:
        _parse_non_order_by(template % role)
    cause = exc_info.value.__cause__
    assert isinstance(cause, InvalidQuerySyntax)
    assert "is invalid" in str(cause)


@pytest.mark.parametrize("role", ["a", "cleanliness", "role_1", "0", "3", "a_b_c"])
def test_valid_role_values_are_accepted(role: str) -> None:  # noqa: D103
    param_sets = _parse_non_order_by("{{ Dimension('listing__grade', role=%r) }}" % role)
    assert param_sets.dimension_call_parameter_sets[0].role == role


def test_role_is_kept_by_rebuilt_descriptions() -> None:  # noqa: D103
    description = ObjectBuilderItemDescription(
        item_type=QueryItemType.DIMENSION,
        item_name="listing__grade",
        entity_path=(),
        group_by_for_metric_item=(),
        time_granularity_name=None,
        date_part_name=None,
        descending=True,
        role="cleanliness",
    )
    assert description.create_modified(time_granularity_name="month").role == "cleanliness"
    assert description.with_descending_unset().role == "cleanliness"
    assert description.create_modified(role="comfort").role == "comfort"
