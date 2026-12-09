from __future__ import annotations

from typing import Dict, Mapping, Optional

import pytest
from metricflow_semantics.model.semantic_manifest_lookup import SemanticManifestLookup
from metricflow_semantics.test_helpers.manifest_helpers import mf_load_manifest_from_yaml_directory
from metricflow_semantics.test_helpers.semantic_manifest_yamls.sg_06_role_key import SG_06_ROLE_KEY

from metricflow.engine.metricflow_engine import MetricFlowEngine
from metricflow.engine.models import Dimension, Entity
from metricflow.protocols.sql_client import SqlClient
from metricflow_semantic_interfaces.implementations.elements.entity import PydanticEntity
from metricflow_semantic_interfaces.references import SemanticModelReference
from metricflow_semantic_interfaces.type_enums import EntityType


@pytest.fixture(scope="module")
def role_key_engine(sql_client: SqlClient, template_mapping: Dict[str, str]) -> MetricFlowEngine:  # noqa: D103
    manifest = mf_load_manifest_from_yaml_directory(SG_06_ROLE_KEY.directory, template_mapping)
    return MetricFlowEngine(semantic_manifest_lookup=SemanticManifestLookup(manifest), sql_client=sql_client)


def _dimensions_by_dunder_name(dimensions: list[Dimension]) -> Mapping[str, Dimension]:
    return {dimension.granularity_free_dunder_name: dimension for dimension in dimensions}


def test_list_dimensions_for_metrics_exposes_role_key(role_key_engine: MetricFlowEngine) -> None:  # noqa: D103
    dimensions = _dimensions_by_dunder_name(role_key_engine.list_dimensions(metric_names=["bookings"]))

    # The join that needs a role is only possible with one, so the dimension is listed as requiring one.
    assert dimensions["listing__score_value"].role_key == "score_kind"
    assert dimensions["listing__score_value"].requires_role is True
    assert dimensions["listing__scored_at"].role_key == "score_kind"
    assert dimensions["listing__scored_at"].requires_role is True
    assert dimensions["listing__owner__owner_rating"].role_key == "owner_score_kind"
    assert dimensions["listing__owner__owner_rating"].requires_role is True

    assert dimensions["listing__country"].role_key is None
    assert dimensions["listing__country"].requires_role is False


def test_list_dimensions_for_metric_without_join_in_role(role_key_engine: MetricFlowEngine) -> None:  # noqa: D103
    dimensions = _dimensions_by_dunder_name(role_key_engine.list_dimensions(metric_names=["scores_recorded"]))

    assert dimensions["score__score_value"].role_key == "score_kind"
    assert dimensions["score__score_value"].requires_role is False
    assert dimensions["listing__score_value"].role_key == "score_kind"
    assert dimensions["listing__score_value"].requires_role is True


def test_list_dimensions_without_metrics_exposes_role_key(role_key_engine: MetricFlowEngine) -> None:  # noqa: D103
    dimensions = {
        (dimension.semantic_model_reference.semantic_model_name, dimension.name): dimension  # type: ignore[union-attr]
        for dimension in role_key_engine.list_dimensions()
    }

    score_value = dimensions[("listing_scores_source", "score_value")]
    assert score_value.role_key == "score_kind"
    assert score_value.requires_role is False
    assert dimensions[("listings_source", "country")].role_key is None


def test_list_group_bys_exposes_role_key(role_key_engine: MetricFlowEngine) -> None:  # noqa: D103
    group_bys = role_key_engine.list_group_bys(metric_names=["bookings"])

    dimensions = [group_by for group_by in group_bys if isinstance(group_by, Dimension)]
    assert _dimensions_by_dunder_name(dimensions)["listing__score_value"].requires_role is True


def test_role_values_are_not_listed(role_key_engine: MetricFlowEngine) -> None:  # noqa: D103
    dunder_names = [dimension.dunder_name for dimension in role_key_engine.list_dimensions(metric_names=["bookings"])]

    assert len(dunder_names) == len(set(dunder_names))
    assert "listing__score_value___special" not in dunder_names


@pytest.mark.parametrize(("identity_name", "expected_identity"), ((None, "guest"), ("user", "user")))
def test_entity_exposes_identity(identity_name: Optional[str], expected_identity: str) -> None:  # noqa: D103
    pydantic_entity = PydanticEntity(
        name="guest",
        description=None,
        type=EntityType.FOREIGN,
        role=None,
        entity=identity_name,
        config=None,
    )

    entity = Entity.from_pydantic(pydantic_entity, SemanticModelReference("bookings_source"))

    assert entity.identity == expected_identity
