from __future__ import annotations

from collections.abc import Iterator
from typing import Sequence

import pytest
from metricflow_semantics.model.semantic_manifest_lookup import SemanticManifestLookup
from metricflow_semantics.naming.object_builder_scheme import ObjectBuilderNamingScheme
from metricflow_semantics.query.group_by_item.group_by_item_resolver import GroupByItemResolver
from metricflow_semantics.query.group_by_item.resolution_dag.dag_builder import GroupByItemResolutionDagBuilder
from metricflow_semantics.toolkit.mf_graph.path_finding.pathfinder import MetricFlowPathfinder

from metricflow_semantic_interfaces.protocols import SemanticManifest
from metricflow_semantic_interfaces.references import MetricReference


class _PathfinderCallCounter:
    def __init__(self) -> None:
        self.call_count = 0


@pytest.fixture
def pathfinder_call_counter(monkeypatch: pytest.MonkeyPatch) -> Iterator[_PathfinderCallCounter]:  # noqa: D103
    counter = _PathfinderCallCounter()
    original_find_paths_dfs = MetricFlowPathfinder.find_paths_dfs
    original_find_descendants = MetricFlowPathfinder.find_descendants

    def _counting_find_paths_dfs(self: object, *args: object, **kwargs: object) -> object:
        counter.call_count += 1
        return original_find_paths_dfs(self, *args, **kwargs)  # type: ignore[arg-type, misc, type-var]

    def _counting_find_descendants(self: object, *args: object, **kwargs: object) -> object:
        counter.call_count += 1
        return original_find_descendants(self, *args, **kwargs)  # type: ignore[arg-type, misc, type-var]

    monkeypatch.setattr(MetricFlowPathfinder, "find_paths_dfs", _counting_find_paths_dfs)
    monkeypatch.setattr(MetricFlowPathfinder, "find_descendants", _counting_find_descendants)
    yield counter


def _count_pathfinder_calls_for_roles(
    manifest: SemanticManifest, counter: _PathfinderCallCounter, roles: Sequence[str]
) -> int:
    lookup = SemanticManifestLookup(manifest)
    resolver = GroupByItemResolver(
        manifest_lookup=lookup,
        resolution_dag=GroupByItemResolutionDagBuilder(manifest_lookup=lookup).build(
            metric_references=(MetricReference("bookings"), MetricReference("views")),
            where_filter_intersection=None,
        ),
    )
    counter.call_count = 0
    for role in roles:
        for input_str, role_key_is_dynamic in (
            (f"Dimension('listing__score_value', role='{role}')", False),
            (f"TimeDimension('listing__scored_at', 'month', role='{role}')", False),
            (f"Dimension('owner__owner_rating', entity_path=['listing'], role='{role}')", True),
        ):
            resolution = resolver.resolve_matching_item_for_querying(
                spec_pattern=ObjectBuilderNamingScheme().spec_pattern(input_str, semantic_manifest_lookup=lookup),
                suggestion_generator=None,
            )
            if role == "special":
                continue
            if role_key_is_dynamic:
                assert resolution.spec is not None
                assert resolution.spec.role == role
            else:
                assert resolution.spec is None
    return counter.call_count


def test_pathfinder_calls_do_not_depend_on_the_number_of_role_values(
    sg_06_role_key_manifest: SemanticManifest, pathfinder_call_counter: _PathfinderCallCounter
) -> None:
    """Role values that no semantic model declares share one equivalence class, so they share the graph results."""
    calls_for_one_role = _count_pathfinder_calls_for_roles(
        sg_06_role_key_manifest, pathfinder_call_counter, ("value_0",)
    )
    calls_for_many_roles = _count_pathfinder_calls_for_roles(
        sg_06_role_key_manifest, pathfinder_call_counter, tuple(f"value_{i}" for i in range(100))
    )

    assert calls_for_one_role > 0
    assert calls_for_many_roles == calls_for_one_role


def test_pathfinder_calls_depend_on_the_number_of_equivalence_classes(
    sg_06_role_key_manifest: SemanticManifest, pathfinder_call_counter: _PathfinderCallCounter
) -> None:
    """The declared role has its own class, so it needs its own graph results."""
    calls_for_undeclared_role = _count_pathfinder_calls_for_roles(
        sg_06_role_key_manifest, pathfinder_call_counter, ("value_0",)
    )
    calls_for_undeclared_and_declared_roles = _count_pathfinder_calls_for_roles(
        sg_06_role_key_manifest, pathfinder_call_counter, ("value_0", "special")
    )

    assert calls_for_undeclared_and_declared_roles > calls_for_undeclared_role
