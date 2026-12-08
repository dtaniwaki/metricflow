from __future__ import annotations

import itertools
import textwrap
from typing import Dict, List, Mapping, Optional, Set, Tuple

import pytest
from metricflow_semantics.model.semantic_manifest_lookup import SemanticManifestLookup
from metricflow_semantics.model.semantics.entity_join_validity import (
    EntityJoinEndpoint,
    EntityJoinType,
    EntityJoinValidator,
)
from metricflow_semantics.model.semantics.semantic_model_join_evaluator import SemanticModelJoinEvaluator
from metricflow_semantics.semantic_graph.builder.entity_join_subgraph import EntityJoinSubgraphGenerator
from metricflow_semantics.semantic_graph.edges.sg_edges import JoinToModelEdge
from metricflow_semantics.semantic_graph.lookups.manifest_object_lookup import ManifestObjectLookup
from metricflow_semantics.semantic_graph.nodes.entity_nodes import JoinedModelNode
from metricflow_semantics.semantic_graph.sg_interfaces import SemanticGraphEdge
from metricflow_semantics.test_helpers.example_project_configuration import (
    EXAMPLE_PROJECT_CONFIGURATION_YAML_CONFIG_FILE,
)

from metricflow_semantic_interfaces.parsing.dir_to_model import parse_yaml_files_to_validation_ready_semantic_manifest
from metricflow_semantic_interfaces.parsing.objects import YamlConfigFile
from metricflow_semantic_interfaces.references import EntityReference, SemanticModelReference
from metricflow_semantic_interfaces.type_enums import EntityType

_P, _U, _F, _N = EntityType.PRIMARY, EntityType.UNIQUE, EntityType.FOREIGN, EntityType.NATURAL

_VALID_TYPE_PAIRS: Set[Tuple[EntityType, EntityType]] = {
    (_P, _N),
    (_P, _P),
    (_P, _U),
    (_U, _N),
    (_U, _P),
    (_U, _U),
    (_F, _N),
    (_F, _P),
    (_F, _U),
    (_N, _P),
    (_N, _U),
}


def _expected_join_type(
    left_type: EntityType, right_type: EntityType, left_has_validity: bool, right_has_validity: bool
) -> Optional[EntityJoinType]:
    if left_has_validity and right_has_validity:
        return None
    if right_type is _N and not right_has_validity:
        return None
    if (left_type, right_type) not in _VALID_TYPE_PAIRS:
        return None
    return EntityJoinType(left_entity_type=left_type, right_entity_type=right_type)


@pytest.mark.parametrize(
    "left_type,right_type,left_has_validity,right_has_validity",
    list(itertools.product(EntityType, EntityType, (False, True), (False, True))),
)
def test_validator_join_type_table(
    left_type: EntityType, right_type: EntityType, left_has_validity: bool, right_has_validity: bool
) -> None:
    """Checks the validator against an independently written table for every combination."""
    assert EntityJoinValidator.evaluate(
        left=EntityJoinEndpoint(entity_type=left_type, has_validity_dimensions=left_has_validity),
        right=EntityJoinEndpoint(entity_type=right_type, has_validity_dimensions=right_has_validity),
    ) == _expected_join_type(left_type, right_type, left_has_validity, right_has_validity)


def _model_name(entity_type: EntityType, has_validity: bool) -> str:
    return f"{entity_type.value}_{'valid' if has_validity else 'plain'}_model"


def _model_yaml(entity_type: EntityType, has_validity: bool) -> str:
    validity_dimensions = (
        textwrap.indent(
            textwrap.dedent(
                """\

                - name: valid_from
                  type: time
                  type_params:
                    time_granularity: day
                    validity_params:
                      is_start: True
                - name: valid_to
                  type: time
                  type_params:
                    time_granularity: day
                    validity_params:
                      is_end: True"""
            ),
            "            ",
        )
        if has_validity
        else ""
    )
    primary_entity_line = "" if entity_type is EntityType.PRIMARY else "primary_entity: owner"
    return textwrap.dedent(
        f"""\
        semantic_model:
          name: {_model_name(entity_type, has_validity)}
          node_relation:
            schema_name: some_schema
            alias: {_model_name(entity_type, has_validity)}_table
          dimensions:
            - name: category
              type: categorical{validity_dimensions}
          {primary_entity_line}
          entities:
            - name: key
              type: {entity_type.value}
              expr: key_column
        """
    )


def test_graph_and_dataflow_agree_on_entity_joins() -> None:
    """Checks that the semantic graph and the dataflow evaluator accept the same joins with the same join types."""
    combinations = list(itertools.product(EntityType, (False, True)))
    yaml_files = [EXAMPLE_PROJECT_CONFIGURATION_YAML_CONFIG_FILE] + [
        YamlConfigFile(
            filepath=f"{_model_name(entity_type, has_validity)}.yaml",
            contents=_model_yaml(entity_type, has_validity),
        )
        for entity_type, has_validity in combinations
    ]
    semantic_manifest = parse_yaml_files_to_validation_ready_semantic_manifest(
        yaml_files, apply_transformations=True
    ).semantic_manifest

    edge_list: List[SemanticGraphEdge] = []
    EntityJoinSubgraphGenerator(ManifestObjectLookup(semantic_manifest)).add_edges_for_manifest(edge_list)
    graph_joins: Set[Tuple[str, str]] = set()
    for edge in edge_list:
        if isinstance(edge, JoinToModelEdge) and isinstance(edge.tail_node, JoinedModelNode):
            graph_joins.add((edge.tail_node.model_id.model_name, edge.right_model_id.model_name))

    evaluator = SemanticModelJoinEvaluator(SemanticManifestLookup(semantic_manifest).semantic_model_lookup)
    dataflow_join_types: Dict[Tuple[str, str], Optional[EntityJoinType]] = {}
    for left, right in itertools.permutations(combinations, 2):
        left_name = _model_name(*left)
        right_name = _model_name(*right)
        dataflow_join_types[(left_name, right_name)] = evaluator.get_valid_semantic_model_entity_join_type(
            left_semantic_model_reference=SemanticModelReference(left_name),
            right_semantic_model_reference=SemanticModelReference(right_name),
            on_entity_reference=EntityReference("key"),
        )

    expected_join_types: Mapping[Tuple[str, str], Optional[EntityJoinType]] = {
        (_model_name(*left), _model_name(*right)): _expected_join_type(left[0], right[0], left[1], right[1])
        for left, right in itertools.permutations(combinations, 2)
    }
    assert dataflow_join_types == expected_join_types
    assert graph_joins == {pair for pair, join_type in expected_join_types.items() if join_type is not None}
