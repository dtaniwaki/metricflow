from __future__ import annotations

import logging

from metricflow_semantics.semantic_graph.builder.categorical_dimension_subgraph import (
    CategoricalDimensionSubgraphGenerator,
)
from metricflow_semantics.semantic_graph.builder.subgraph_generator import SemanticSubgraphGenerator
from metricflow_semantics.semantic_graph.builder.time_dimension_subgraph import TimeDimensionSubgraphGenerator
from metricflow_semantics.semantic_graph.edges.sg_edges import RoleOnlyJoinEdge
from metricflow_semantics.semantic_graph.lookups.join_lookup import SemanticModelJoinLookup
from metricflow_semantics.semantic_graph.lookups.manifest_object_lookup import ManifestObjectLookup
from metricflow_semantics.semantic_graph.lookups.model_object_lookup import ModelObjectLookup
from metricflow_semantics.semantic_graph.model_id import SemanticModelId
from metricflow_semantics.semantic_graph.nodes.entity_nodes import (
    JoinedModelNode,
    LocalModelNode,
    RoleJoinedModelNode,
)
from metricflow_semantics.semantic_graph.sg_interfaces import SemanticGraphEdge
from typing_extensions import override

logger = logging.getLogger(__name__)


class RoleOnlyJoinSubgraphGenerator(SemanticSubgraphGenerator):
    """Generator for the joins that are only valid when a role is bound to the queried item.

    A semantic model with a role key can declare that an entity has a different type inside a role. If that type
    makes a join valid, but the declared type does not, the join is added with edges that lead to a
    `RoleJoinedModelNode`. That node only has edges to the dimensions of the model, and the edges are labeled so that
    resolution without a role does not use them.

    The number of edges depends on the number of role-value equivalence classes, not on the role values that queries
    use.
    """

    @override
    def __init__(self, manifest_object_lookup: ManifestObjectLookup) -> None:
        super().__init__(manifest_object_lookup)
        self._join_lookup = SemanticModelJoinLookup(manifest_object_lookup)
        self._categorical_generator = CategoricalDimensionSubgraphGenerator(manifest_object_lookup)
        self._time_dimension_generator = TimeDimensionSubgraphGenerator(manifest_object_lookup)

    @override
    def add_edges_for_manifest(self, edge_list: list[SemanticGraphEdge]) -> None:
        role_lookup = self._manifest_object_lookup.role_lookup
        if len(role_lookup.model_names_with_role_key) == 0:
            return

        role_joined_lookups: dict[SemanticModelId, ModelObjectLookup] = {}
        for lookup in self._manifest_object_lookup.model_object_lookups:
            left_model_id = lookup.model_id
            left_joined_model_node = JoinedModelNode.get_instance(left_model_id)
            left_local_model_node = LocalModelNode.get_instance(left_model_id)

            for right_model_id, descriptors in self._join_lookup.get_role_only_join_descriptors(left_model_id).items():
                role_joined_lookups[right_model_id] = self._manifest_object_lookup.model_id_to_lookup[right_model_id]
                role_joined_model_node = RoleJoinedModelNode.get_instance(right_model_id)
                for descriptor in descriptors:
                    for tail_node in (left_joined_model_node, left_local_model_node):
                        edge_list.append(
                            RoleOnlyJoinEdge.create(
                                tail_node=tail_node,
                                head_node=role_joined_model_node,
                                entity_link_name=descriptor.entity_name,
                                right_model_id=right_model_id,
                                declared_role=descriptor.role_class.declared_role,
                            )
                        )

            role_class_to_entity_names = self._join_lookup.get_role_only_local_entities(left_model_id)
            if len(role_class_to_entity_names) > 0:
                role_joined_lookups[left_model_id] = lookup
            for role_class, entity_names in role_class_to_entity_names.items():
                for entity_name in entity_names:
                    edge_list.append(
                        RoleOnlyJoinEdge.create(
                            tail_node=left_local_model_node,
                            head_node=RoleJoinedModelNode.get_instance(left_model_id),
                            entity_link_name=entity_name,
                            right_model_id=None,
                            declared_role=role_class.declared_role,
                        )
                    )

        for lookup in role_joined_lookups.values():
            role_joined_model_node = RoleJoinedModelNode.get_instance(lookup.model_id)
            self._categorical_generator.add_edges_from_model_node(lookup, role_joined_model_node, edge_list)
            self._time_dimension_generator.add_edges_from_model_node(lookup, role_joined_model_node, edge_list)
