from __future__ import annotations

import pytest
from metricflow_semantics.errors.error_classes import InvalidQueryException
from metricflow_semantics.model.semantic_manifest_lookup import SemanticManifestLookup
from metricflow_semantics.query.query_parser import MetricFlowQueryParser


@pytest.mark.parametrize(
    ("group_by_name", "expected_reason"),
    [
        ("Dimension('listing__country', role='Cleanliness')", "The role 'Cleanliness' is invalid."),
        ("Dimension('listing__country', role='')", "The role '' is invalid."),
        ("Entity('listing', role='cleanliness')", "`role` is not supported for Entity(...)"),
        ("Dimension('a__b__country')", "Name is in an incorrect format: 'a__b__country'"),
    ],
)
def test_group_by_string_error_includes_the_reason(  # noqa: D103
    simple_semantic_manifest_lookup: SemanticManifestLookup, group_by_name: str, expected_reason: str
) -> None:
    query_parser = MetricFlowQueryParser(simple_semantic_manifest_lookup)

    with pytest.raises(InvalidQueryException) as exc_info:
        query_parser.parse_and_validate_query(metric_names=("bookings",), group_by_names=(group_by_name,))

    assert expected_reason in str(exc_info.value)


def test_group_by_string_error_without_a_reason_is_unchanged(  # noqa: D103
    simple_semantic_manifest_lookup: SemanticManifestLookup,
) -> None:
    query_parser = MetricFlowQueryParser(simple_semantic_manifest_lookup)

    with pytest.raises(InvalidQueryException) as exc_info:
        query_parser.parse_and_validate_query(
            metric_names=("bookings",), group_by_names=("Dimension('listing__country'",)
        )

    assert "does not match any of the known formats." in str(exc_info.value)
    assert "does not match any of the known formats. " not in str(exc_info.value)
