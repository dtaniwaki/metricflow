from __future__ import annotations

from typing import Optional

from metricflow_semantics.model.linkable_element_property import GroupByItemProperty
from metricflow_semantics.model.semantics.linkable_element import LinkableElementType
from metricflow_semantics.semantic_graph.trie_resolver.dunder_name_descriptor import DunderNameDescriptor


def _descriptor(role_key: Optional[str]) -> DunderNameDescriptor:
    return DunderNameDescriptor(
        element_type=LinkableElementType.DIMENSION,
        time_grain=None,
        date_part=None,
        element_properties=(GroupByItemProperty.ROLEABLE,) if role_key is not None else (),
        origin_model_ids=(),
        derived_from_model_ids=(),
        entity_key_queries_for_group_by_metric=(),
        role_key=role_key,
    )


def test_merge_keeps_a_shared_role_key() -> None:  # noqa: D103
    merged = _descriptor("kind").merge(_descriptor("kind"))

    assert merged.role_key == "kind"
    assert GroupByItemProperty.ROLEABLE in merged.element_properties


def test_merge_with_different_role_keys_is_not_roleable_in_either_order() -> None:  # noqa: D103
    for first, second in (("kind", "other_kind"), ("kind", None), (None, "kind")):
        merged = _descriptor(first).merge(_descriptor(second))

        assert merged.role_key is None, (first, second)
        assert GroupByItemProperty.ROLEABLE not in merged.element_properties, (first, second)
