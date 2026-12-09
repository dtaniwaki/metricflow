from __future__ import annotations

from typing import List, Optional

import pytest

from dbt_metricflow.cli.utils import parse_comma_separated_inputs


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (None, None),
        ("bookings", ["bookings"]),
        ("bookings, listings", ["bookings", "listings"]),
        ("Dimension('a__b', role='c')", ["Dimension('a__b', role='c')"]),
        ("Dimension('a__b', role='c'),listing__country", ["Dimension('a__b', role='c')", "listing__country"]),
        (
            "Dimension('a__b', entity_path=['x', 'y'], role='c'), TimeDimension('a__t', 'month', role='d')",
            ["Dimension('a__b', entity_path=['x', 'y'], role='c')", "TimeDimension('a__t', 'month', role='d')"],
        ),
        ('Dimension("a__b", role="c"),x', ['Dimension("a__b", role="c")', "x"]),
        ("Dimension('a,b'),x", ["Dimension('a,b')", "x"]),
        ("Dimension('it\\'s,x'),y", ["Dimension('it\\'s,x')", "y"]),
    ],
)
def test_parse_comma_separated_inputs(value: Optional[str], expected: Optional[List[str]]) -> None:  # noqa: D103
    assert parse_comma_separated_inputs(value) == expected
