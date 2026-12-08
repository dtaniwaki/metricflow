from __future__ import annotations

import pytest
from metricflow_semantics.query.group_by_item.filter_spec_resolution.filter_spec_lookup import (
    FilterSpecResolutionLookUp,
)
from metricflow_semantics.specs.column_assoc import ColumnAssociationResolver
from metricflow_semantics.specs.rendered_spec_tracker import RenderedSpecTracker
from metricflow_semantics.specs.where_filter.where_filter_dimension import WhereFilterDimensionFactory
from metricflow_semantics.specs.where_filter.where_filter_time_dimension import WhereFilterTimeDimensionFactory

from metricflow_semantic_interfaces.errors import InvalidQuerySyntax
from tests_metricflow_semantics.specs.conftest import EXAMPLE_FILTER_LOCATION


def _dimension_factory(column_association_resolver: ColumnAssociationResolver) -> WhereFilterDimensionFactory:
    return WhereFilterDimensionFactory(
        column_association_resolver=column_association_resolver,
        spec_resolution_lookup=FilterSpecResolutionLookUp.empty_instance(),
        where_filter_location=EXAMPLE_FILTER_LOCATION,
        rendered_spec_tracker=RenderedSpecTracker(),
        custom_granularity_names=(),
    )


def _time_dimension_factory(column_association_resolver: ColumnAssociationResolver) -> WhereFilterTimeDimensionFactory:
    return WhereFilterTimeDimensionFactory(
        column_association_resolver=column_association_resolver,
        spec_resolution_lookup=FilterSpecResolutionLookUp.empty_instance(),
        where_filter_location=EXAMPLE_FILTER_LOCATION,
        rendered_spec_tracker=RenderedSpecTracker(),
        custom_granularity_names=(),
    )


def test_role_is_part_of_the_lookup_key(column_association_resolver: ColumnAssociationResolver) -> None:  # noqa: D103
    factory = _dimension_factory(column_association_resolver)
    with pytest.raises(RuntimeError, match="role='cleanliness'"):
        str(factory.create("listing__grade", role="cleanliness"))
    with pytest.raises(RuntimeError) as exc_info:
        str(factory.create("listing__grade"))
    assert "role" not in str(exc_info.value)
    with pytest.raises(RuntimeError, match="role='cleanliness'"):
        str(factory.create("listing__scored_at", role="cleanliness").grain("month"))
    with pytest.raises(RuntimeError, match="role='cleanliness'"):
        str(factory.create("listing__scored_at", role="cleanliness").date_part("year"))
    with pytest.raises(RuntimeError, match="role='cleanliness'"):
        str(
            _time_dimension_factory(column_association_resolver).create(
                "listing__scored_at", "month", role="cleanliness"
            )
        )


@pytest.mark.parametrize("role", ["Bad", "a b", "", "a__b"])
def test_invalid_role_is_rejected(column_association_resolver: ColumnAssociationResolver, role: str) -> None:
    """Dimension and time dimension factories reject role values that are not valid."""
    with pytest.raises(InvalidQuerySyntax):
        _dimension_factory(column_association_resolver).create("listing__grade", role=role)
    with pytest.raises(InvalidQuerySyntax):
        _time_dimension_factory(column_association_resolver).create("listing__scored_at", "month", role=role)
