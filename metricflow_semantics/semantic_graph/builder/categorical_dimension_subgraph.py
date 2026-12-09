from __future__ import annotations

import logging

from metricflow_semantics.model.linkable_element_property import GroupByItemProperty
from metricflow_semantics.semantic_graph.attribute_resolution.attribute_recipe_step import AttributeRecipeStep
from metricflow_semantics.semantic_graph.builder.subgraph_generator import (
    SemanticSubgraphGenerator,
)
from metricflow_semantics.semantic_graph.edges.sg_edges import EntityAttributeEdge
from metricflow_semantics.semantic_graph.lookups.model_object_lookup import (
    ModelObjectLookup,
)
from metricflow_semantics.semantic_graph.nodes.attribute_nodes import (
    AttributeNode,
    CategoricalDimensionAttributeNode,
)
from metricflow_semantics.semantic_graph.nodes.entity_nodes import (
    JoinedModelNode,
)
from metricflow_semantics.semantic_graph.sg_interfaces import (
    SemanticGraphEdge,
    SemanticGraphNode,
)
from typing_extensions import override

from metricflow_semantic_interfaces.enum_extension import assert_values_exhausted
from metricflow_semantic_interfaces.type_enums import DimensionType

logger = logging.getLogger(__name__)


class CategoricalDimensionSubgraphGenerator(SemanticSubgraphGenerator):
    """Generator that adds edges for categorical dimensions.

    This generator add edges from the joined-model nodes to the relevant categorical-dimension nodes.
    """

    @override
    def add_edges_for_manifest(self, edge_list: list[SemanticGraphEdge]) -> None:
        for lookup in self._manifest_object_lookup.model_object_lookups:
            self._add_edges_for_model(lookup, edge_list)

    def _get_named_nodes_for_categorical_dimensions(self, lookup: ModelObjectLookup) -> list[tuple[str, AttributeNode]]:
        attribute_nodes: list[tuple[str, AttributeNode]] = []

        for dimension in lookup.semantic_model.dimensions:
            if dimension.type is DimensionType.CATEGORICAL:
                attribute_nodes.append((dimension.name, CategoricalDimensionAttributeNode.get_instance(dimension.name)))
            elif dimension.type is DimensionType.TIME:
                pass
            else:
                assert_values_exhausted(dimension.type)

        return attribute_nodes

    def _add_edges_for_model(self, lookup: ModelObjectLookup, edge_list: list[SemanticGraphEdge]) -> None:
        self.add_edges_from_model_node(
            lookup=lookup,
            semantic_model_node=JoinedModelNode.get_instance(lookup.model_id),
            edge_list=edge_list,
        )

    def add_edges_from_model_node(
        self,
        lookup: ModelObjectLookup,
        semantic_model_node: SemanticGraphNode,
        edge_list: list[SemanticGraphEdge],
    ) -> None:
        """Add edges from the given node to the categorical dimensions of the model."""
        role_key_dimension = self._manifest_object_lookup.role_lookup.role_key_dimension(lookup.semantic_model.name)
        roleable_recipe_step = (
            AttributeRecipeStep(
                add_properties=(GroupByItemProperty.ROLEABLE,),
                set_role_key=role_key_dimension,
            )
            if role_key_dimension is not None
            else None
        )
        edge_list.extend(
            [
                EntityAttributeEdge.create(
                    tail_node=semantic_model_node,
                    head_node=attribute_node,
                    # The role key dimension is always equal to the role, so it does not accept a role.
                    recipe_step=None if attribute_name == role_key_dimension else roleable_recipe_step,
                )
                for attribute_name, attribute_node in self._get_named_nodes_for_categorical_dimensions(lookup)
            ]
        )
