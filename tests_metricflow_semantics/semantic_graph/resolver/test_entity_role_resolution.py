from __future__ import annotations

import pytest
from _pytest.fixtures import FixtureRequest
from metricflow_semantics.semantic_graph.attribute_resolution.sg_linkable_spec_resolver import (
    SemanticGraphGroupByItemSetResolver,
)
from metricflow_semantics.test_helpers.config_helpers import MetricFlowTestConfiguration

from metricflow_semantic_interfaces.protocols import SemanticManifest
from metricflow_semantic_interfaces.references import MetricReference
from tests_metricflow_semantics.semantic_graph.sg_fixtures import SemanticGraphTestFixture


@pytest.fixture
def role_manifest_resolver(  # noqa: D103
    request: FixtureRequest,
    mf_test_configuration: MetricFlowTestConfiguration,
    role_manifest: SemanticManifest,
) -> SemanticGraphGroupByItemSetResolver:
    return SemanticGraphTestFixture(
        request=request, snapshot_configuration=mf_test_configuration, semantic_manifest=role_manifest
    ).sg_resolver


def _available_names(resolver: SemanticGraphGroupByItemSetResolver) -> list[str]:
    group_by_item_set = resolver.get_common_set(metric_references=(MetricReference("bookings"),), set_filter=None)
    return [annotated_spec.spec.dunder_name for annotated_spec in group_by_item_set.annotated_specs]


def test_entity_roles_are_distinct_group_by_items(  # noqa: D103
    role_manifest_resolver: SemanticGraphGroupByItemSetResolver,
) -> None:
    names = _available_names(role_manifest_resolver)

    assert "guest__home_state" in names
    assert "host__home_state" in names
    assert len(names) == len(set(names))


def test_entity_role_is_not_reachable_by_identity_name(  # noqa: D103
    role_manifest_resolver: SemanticGraphGroupByItemSetResolver,
) -> None:
    names = _available_names(role_manifest_resolver)

    assert "user__home_state" not in names


def test_entity_role_multi_hop(role_manifest_resolver: SemanticGraphGroupByItemSetResolver) -> None:  # noqa: D103
    names = _available_names(role_manifest_resolver)

    assert "guest__home_listing__country" in names
    assert "host__home_listing__country" in names
