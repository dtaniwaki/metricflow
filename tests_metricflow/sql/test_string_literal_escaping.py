from __future__ import annotations

import pytest
from metricflow_semantics.sql.sql_exprs import SqlStringLiteralExpression

from metricflow.sql.render.athena import AthenaSqlExpressionRenderer
from metricflow.sql.render.big_query import BigQuerySqlExpressionRenderer
from metricflow.sql.render.clickhouse import ClickHouseSqlExpressionRenderer
from metricflow.sql.render.databricks import DatabricksSqlExpressionRenderer
from metricflow.sql.render.duckdb_renderer import DuckDbSqlExpressionRenderer
from metricflow.sql.render.expr_renderer import DefaultSqlExpressionRenderer
from metricflow.sql.render.postgres import PostgresSqlExpressionRenderer
from metricflow.sql.render.redshift import RedshiftSqlExpressionRenderer
from metricflow.sql.render.snowflake import SnowflakeSqlExpressionRenderer
from metricflow.sql.render.trino import TrinoSqlExpressionRenderer
from metricflow.sql.render.vertica import VerticaSqlExpressionRenderer

QUOTE_AND_BACKSLASH = "it's a\\b"


@pytest.mark.parametrize(
    ("renderer", "expected_sql"),
    (
        (DefaultSqlExpressionRenderer(), "'it''s a\\b'"),
        (DuckDbSqlExpressionRenderer(), "'it''s a\\b'"),
        (PostgresSqlExpressionRenderer(), "'it''s a\\b'"),
        (TrinoSqlExpressionRenderer(), "'it''s a\\b'"),
        (AthenaSqlExpressionRenderer(), "'it''s a\\b'"),
        (VerticaSqlExpressionRenderer(), "'it''s a\\b'"),
        (SnowflakeSqlExpressionRenderer(), "'it''s a\\\\b'"),
        (RedshiftSqlExpressionRenderer(), "'it''s a\\\\b'"),
        (ClickHouseSqlExpressionRenderer(), "'it''s a\\\\b'"),
        (BigQuerySqlExpressionRenderer(), "'it\\'s a\\\\b'"),
        (DatabricksSqlExpressionRenderer(), "'it\\'s a\\\\b'"),
    ),
    ids=lambda value: type(value).__name__ if not isinstance(value, str) else value,
)
def test_string_literal_escaping_per_dialect(  # noqa: D103
    renderer: DefaultSqlExpressionRenderer, expected_sql: str
) -> None:
    rendered = renderer.render_sql_expr(SqlStringLiteralExpression.create(QUOTE_AND_BACKSLASH))

    assert rendered.sql == expected_sql


def test_string_literal_without_special_characters_is_unchanged() -> None:  # noqa: D103
    rendered = DatabricksSqlExpressionRenderer().render_sql_expr(SqlStringLiteralExpression.create("cleanliness"))

    assert rendered.sql == "'cleanliness'"
