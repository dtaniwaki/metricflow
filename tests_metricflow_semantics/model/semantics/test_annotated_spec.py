from __future__ import annotations

import pytest
from metricflow_semantics.model.linkable_element_property import GroupByItemProperty
from metricflow_semantics.model.semantics.linkable_element import LinkableElementType
from metricflow_semantics.model.semantics.linkable_element_set_base import AnnotatedSpec
from metricflow_semantics.semantic_graph.model_id import SemanticModelId


def _annotated_spec(element_name: str) -> AnnotatedSpec:
    return AnnotatedSpec.create(
        element_type=LinkableElementType.DIMENSION,
        element_name=element_name,
        properties=(GroupByItemProperty.LOCAL,),
        origin_model_ids=(SemanticModelId.get_instance("listings_latest"),),
        derived_from_semantic_models=(),
        entity_links=(),
        metric_subquery_entity_links=None,
        time_grain=None,
        date_part=None,
    )


def test_merge_of_incompatible_specs_raises_runtime_error() -> None:  # noqa: D103
    with pytest.raises(RuntimeError, match="incompatible fields"):
        _annotated_spec("country").merge(_annotated_spec("capacity"))
