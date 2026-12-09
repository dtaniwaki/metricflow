from __future__ import annotations

from typing import Dict

import pytest
from metricflow_semantics.errors.error_classes import InvalidQueryException
from metricflow_semantics.model.semantic_manifest_lookup import SemanticManifestLookup
from metricflow_semantics.test_helpers.manifest_helpers import mf_load_manifest_from_yaml_directory
from metricflow_semantics.test_helpers.semantic_manifest_yamls.sg_07_role_key_invalid_join import (
    SG_07_ROLE_KEY_INVALID_JOIN,
)

from metricflow.engine.metricflow_engine import MetricFlowEngine, MetricFlowQueryRequest
from metricflow.protocols.sql_client import SqlClient


@pytest.fixture(scope="module")
def invalid_join_engine(sql_client: SqlClient, template_mapping: Dict[str, str]) -> MetricFlowEngine:  # noqa: D103
    manifest = mf_load_manifest_from_yaml_directory(SG_07_ROLE_KEY_INVALID_JOIN.directory, template_mapping)
    return MetricFlowEngine(semantic_manifest_lookup=SemanticManifestLookup(manifest), sql_client=sql_client)


def _explain(engine: MetricFlowEngine, metric_name: str, group_by_name: str) -> str:
    return engine.explain(
        MetricFlowQueryRequest.create(metric_names=[metric_name], group_by_names=[group_by_name])
    ).sql_statement.sql


def test_role_that_keeps_the_join_valid_renders(invalid_join_engine: MetricFlowEngine) -> None:  # noqa: D103
    assert "listing_reviews_source" in _explain(
        invalid_join_engine, "bookings", "Dimension('listing__review_text', role='fine')"
    )


def test_role_that_makes_the_join_invalid_is_refused_by_query_resolution(  # noqa: D103
    invalid_join_engine: MetricFlowEngine,
) -> None:
    with pytest.raises(InvalidQueryException) as exc_info:
        _explain(invalid_join_engine, "bookings", "Dimension('listing__review_text', role='blocked')")

    message = str(exc_info.value)
    assert "listing__review_text" in message
    assert "'blocked'" in message
    assert "join invalid" in message


def test_items_of_the_model_itself_are_available_in_the_role(  # noqa: D103
    invalid_join_engine: MetricFlowEngine,
) -> None:
    assert "listing_reviews_source" in _explain(
        invalid_join_engine, "reviews_recorded", "Dimension('review__review_text', role='blocked')"
    )


def test_role_that_makes_the_local_entity_invalid_is_refused_by_query_resolution(  # noqa: D103
    invalid_join_engine: MetricFlowEngine,
) -> None:
    with pytest.raises(InvalidQueryException) as exc_info:
        _explain(invalid_join_engine, "reviews_recorded", "Dimension('listing__review_text', role='blocked')")

    assert "join invalid" in str(exc_info.value)


def test_local_entity_is_available_in_a_role_that_keeps_it_valid(  # noqa: D103
    invalid_join_engine: MetricFlowEngine,
) -> None:
    assert "listing_reviews_source" in _explain(
        invalid_join_engine, "reviews_recorded", "Dimension('listing__review_text', role='fine')"
    )


def test_role_that_makes_the_last_join_of_a_multi_hop_invalid_is_refused(  # noqa: D103
    invalid_join_engine: MetricFlowEngine,
) -> None:
    with pytest.raises(InvalidQueryException) as exc_info:
        _explain(
            invalid_join_engine,
            "bookings",
            "Dimension('owner__owner_review_text', entity_path=['listing'], role='blocked')",
        )

    assert "join invalid" in str(exc_info.value)


def test_role_renders_after_a_join_that_the_role_would_make_invalid(  # noqa: D103
    invalid_join_engine: MetricFlowEngine,
) -> None:
    sql = _explain(
        invalid_join_engine,
        "bookings",
        "Dimension('reviewer__reviewer_name', entity_path=['listing'], role='blocked')",
    )

    assert "reviewers_source" in sql
