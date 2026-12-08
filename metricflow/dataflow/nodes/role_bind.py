from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Sequence

from metricflow_semantics.dag.id_prefix import IdPrefix, StaticIdPrefix
from metricflow_semantics.dag.mf_dag import DisplayedProperty
from metricflow_semantics.specs.dimension_spec import DimensionSpec
from metricflow_semantics.toolkit.visitor import VisitorOutputT

from metricflow.dataflow.dataflow_plan import DataflowPlanNode, RoleBinding
from metricflow.dataflow.dataflow_plan_visitor import DataflowPlanNodeVisitor


@dataclass(frozen=True, eq=False)
class RoleBindNode(DataflowPlanNode):
    """Restrict the input to the rows where the key dimension equals the role, and tag its dimensions with the role.

    The output has no simple-metric inputs. Dimension and time dimension instances are re-specced to carry the role,
    while entity instances are kept as-is. The key dimension is not in the output as it always equals the role.

    Attributes:
        key_dimension_spec: The dimension whose value selects the role.
        role: The value of the key dimension to keep.
    """

    key_dimension_spec: DimensionSpec
    role: str

    def __post_init__(self) -> None:  # noqa: D105
        super().__post_init__()
        assert len(self.parent_nodes) == 1

    @staticmethod
    def create(  # noqa: D102
        parent_node: DataflowPlanNode, key_dimension_spec: DimensionSpec, role: str
    ) -> RoleBindNode:
        return RoleBindNode(parent_nodes=(parent_node,), key_dimension_spec=key_dimension_spec, role=role)

    @classmethod
    def id_prefix(cls) -> IdPrefix:  # noqa: D102
        return StaticIdPrefix.DATAFLOW_NODE_ROLE_BIND_ID_PREFIX

    def accept(self, visitor: DataflowPlanNodeVisitor[VisitorOutputT]) -> VisitorOutputT:  # noqa: D102
        return visitor.visit_role_bind_node(self)

    @property
    def description(self) -> str:  # noqa: D102
        return f"Bind Role: {self.role}"

    @property
    def parent_node(self) -> DataflowPlanNode:  # noqa: D102
        return self.parent_nodes[0]

    @property
    def role_binding(self) -> Optional[RoleBinding]:  # noqa: D102
        return RoleBinding(key_dimension_name=self.key_dimension_spec.element_name, role=self.role)

    @property
    def displayed_properties(self) -> Sequence[DisplayedProperty]:  # noqa: D102
        return tuple(super().displayed_properties) + (
            DisplayedProperty("key_dimension_spec", self.key_dimension_spec),
            DisplayedProperty("role", self.role),
        )

    def functionally_identical(self, other_node: DataflowPlanNode) -> bool:  # noqa: D102
        return (
            isinstance(other_node, self.__class__)
            and other_node.key_dimension_spec == self.key_dimension_spec
            and other_node.role == self.role
        )

    def with_new_parents(self, new_parent_nodes: Sequence[DataflowPlanNode]) -> RoleBindNode:  # noqa: D102
        assert len(new_parent_nodes) == 1
        return RoleBindNode.create(
            parent_node=new_parent_nodes[0], key_dimension_spec=self.key_dimension_spec, role=self.role
        )
