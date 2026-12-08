from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Optional

from metricflow_semantics.specs.instance_spec import InstanceSpecVisitor, LinkableInstanceSpec
from metricflow_semantics.toolkit.visitor import VisitorOutputT
from typing_extensions import override

from metricflow_semantic_interfaces.dataclass_serialization import SerializableDataclass
from metricflow_semantic_interfaces.naming.role import check_role_value
from metricflow_semantic_interfaces.references import DimensionReference, EntityReference


@dataclass(frozen=True)
class DimensionSpec(LinkableInstanceSpec, SerializableDataclass):  # noqa: D101
    role: Optional[str] = None

    def __post_init__(self) -> None:  # noqa: D105
        if self.role is not None:
            check_role_value(self.role)

    @property
    def without_first_entity_link(self) -> DimensionSpec:  # noqa: D102
        assert len(self.entity_links) > 0, f"Spec does not have any entity links: {self}"
        return replace(self, entity_links=self.entity_links[1:], alias=None)

    @property
    def without_entity_links(self) -> DimensionSpec:  # noqa: D102
        return replace(self, entity_links=(), alias=None)

    @staticmethod
    def from_linkable(spec: LinkableInstanceSpec) -> DimensionSpec:  # noqa: D102
        return DimensionSpec(element_name=spec.element_name, entity_links=spec.entity_links, role=spec.role)

    @property
    def reference(self) -> DimensionReference:  # noqa: D102
        return DimensionReference(element_name=self.element_name)

    def accept(self, visitor: InstanceSpecVisitor[VisitorOutputT]) -> VisitorOutputT:  # noqa: D102
        return visitor.visit_dimension_spec(self)

    def with_entity_prefix(self, entity_prefix: EntityReference) -> DimensionSpec:  # noqa: D102
        return replace(self, entity_links=(entity_prefix,) + self.entity_links, alias=None)

    @override
    def with_alias(self, alias: Optional[str]) -> DimensionSpec:  # noqa: D102
        return replace(self, alias=alias)

    def with_role(self, role: Optional[str]) -> DimensionSpec:  # noqa: D102
        return replace(self, role=role)

    def without_role(self) -> DimensionSpec:  # noqa: D102
        return self.with_role(None)
