from __future__ import annotations

from typing import Optional

import pytest
from metricflow_semantics.model.linkable_element_property import GroupByItemProperty
from metricflow_semantics.model.semantics.linkable_element import LinkableElementType
from metricflow_semantics.model.semantics.linkable_element_set_base import AnnotatedSpec
from metricflow_semantics.semantic_graph.model_id import SemanticModelId
from metricflow_semantics.semantic_graph.trie_resolver.dunder_name_descriptor import DunderNameDescriptor
from metricflow_semantics.specs.dimension_spec import DimensionSpec


def _annotated_spec(role: Optional[str], role_key: Optional[str]) -> AnnotatedSpec:
    return AnnotatedSpec.create(
        element_type=LinkableElementType.DIMENSION,
        element_name="score_value",
        properties=(GroupByItemProperty.LOCAL,),
        origin_model_ids=(SemanticModelId.get_instance("listing_scores_source"),),
        derived_from_semantic_models=(),
        entity_links=(),
        metric_subquery_entity_links=None,
        time_grain=None,
        date_part=None,
        role=role,
        role_key=role_key,
    )


def test_role_requires_role_key() -> None:  # noqa: D103
    with pytest.raises(ValueError, match="role key"):
        _annotated_spec(role="peer", role_key=None)


def test_role_with_role_key() -> None:  # noqa: D103
    annotated_spec = _annotated_spec(role="peer", role_key="score_kind")

    assert annotated_spec.spec == DimensionSpec(element_name="score_value", entity_links=(), role="peer")


def test_role_key_without_role() -> None:  # noqa: D103
    annotated_spec = _annotated_spec(role=None, role_key="score_kind")

    assert annotated_spec.spec == DimensionSpec(element_name="score_value", entity_links=())


def test_with_role_requires_role_key() -> None:  # noqa: D103
    assert _annotated_spec(role=None, role_key="score_kind").with_role("peer").role == "peer"
    with pytest.raises(ValueError, match="role key"):
        _annotated_spec(role=None, role_key=None).with_role("peer")


@pytest.mark.parametrize("role_key", ("score_kind", None))
def test_role_key_comes_from_the_generation_path(role_key: Optional[str]) -> None:  # noqa: D103
    annotated_specs = AnnotatedSpec.create_from_indexed_dunder_name(
        ("listing", "score_value"),
        DunderNameDescriptor(
            element_type=LinkableElementType.DIMENSION,
            time_grain=None,
            date_part=None,
            element_properties=(GroupByItemProperty.JOINED,),
            origin_model_ids=(SemanticModelId.get_instance("listing_scores_source"),),
            derived_from_model_ids=(),
            entity_key_queries_for_group_by_metric=(),
            role_key=role_key,
        ),
    )

    assert [annotated_spec.role_key for annotated_spec in annotated_specs] == [role_key]


def test_merge_requires_the_same_role_key() -> None:  # noqa: D103
    with pytest.raises(RuntimeError, match="incompatible"):
        _annotated_spec(role=None, role_key="score_kind").merge(_annotated_spec(role=None, role_key=None))
