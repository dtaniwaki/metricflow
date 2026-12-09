from __future__ import annotations

import pytest
from _pytest.fixtures import FixtureRequest
from metricflow_semantics.model.semantic_manifest_lookup import SemanticManifestLookup
from metricflow_semantics.model.semantics.semantic_model_join_evaluator import SemanticModelJoinEvaluator
from metricflow_semantics.semantic_graph.lookups.join_lookup import SemanticModelJoinLookup
from metricflow_semantics.semantic_graph.lookups.manifest_object_lookup import ManifestObjectLookup

from metricflow_semantic_interfaces.references import EntityReference, SemanticModelReference


@pytest.mark.parametrize(
    "manifest_lookup_fixture_name",
    ("sg_06_role_key_manifest_lookup", "sg_07_role_key_invalid_join_manifest_lookup"),
)
def test_join_validity_in_every_role_class_agrees_with_dataflow_evaluation(  # noqa: D103
    request: FixtureRequest, manifest_lookup_fixture_name: str
) -> None:
    manifest_lookup: SemanticManifestLookup = request.getfixturevalue(manifest_lookup_fixture_name)
    manifest_object_lookup = ManifestObjectLookup(manifest_lookup.semantic_manifest)
    join_lookup = SemanticModelJoinLookup(manifest_object_lookup)
    evaluator = SemanticModelJoinEvaluator(manifest_lookup.semantic_model_lookup)
    role_lookup = manifest_object_lookup.role_lookup
    model_lookups = manifest_object_lookup.model_object_lookups

    compared_count = 0
    invalid_in_a_role_count = 0
    for left_lookup in model_lookups:
        left_model_id = left_lookup.model_id
        join_descriptors = join_lookup.get_join_model_on_right_descriptors(left_model_id)
        role_only_descriptors = join_lookup.get_role_only_join_descriptors(left_model_id)
        for right_lookup in model_lookups:
            right_model_id = right_lookup.model_id
            if right_model_id == left_model_id or not role_lookup.has_role_key(right_model_id.model_name):
                continue
            for left_entity in left_lookup.semantic_model.entities:
                for right_entity in right_lookup.semantic_model.entities:
                    if left_entity.identity != right_entity.identity:
                        continue
                    for role_class in role_lookup.equivalence_classes:
                        graph_valid = any(
                            descriptor.entity_name == left_entity.name
                            and descriptor.right_entity_name == right_entity.name
                            and role_class not in descriptor.invalid_role_classes
                            for descriptor in join_descriptors.get(right_model_id, ())
                        ) or any(
                            descriptor.entity_name == left_entity.name
                            and descriptor.right_entity_name == right_entity.name
                            and descriptor.role_class == role_class
                            for descriptor in role_only_descriptors.get(right_model_id, ())
                        )
                        role = "an_undeclared_value" if role_class.is_undeclared else role_class.declared_role
                        evaluator_valid = evaluator.is_valid_semantic_model_join(
                            left_semantic_model_reference=SemanticModelReference(left_model_id.model_name),
                            right_semantic_model_reference=SemanticModelReference(right_model_id.model_name),
                            on_entity_reference=EntityReference(left_entity.name),
                            right_on_entity_reference=EntityReference(right_entity.name),
                            right_role=role,
                        )
                        assert graph_valid == evaluator_valid, (
                            left_model_id,
                            right_model_id,
                            left_entity.name,
                            right_entity.name,
                            role_class,
                        )
                        compared_count += 1
                        invalid_in_a_role_count += not graph_valid

    assert compared_count > 0
    assert invalid_in_a_role_count > 0
