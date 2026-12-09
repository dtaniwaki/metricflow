from __future__ import annotations

import logging
import re
from typing import Optional

from metricflow_semantics.errors.error_classes import InvalidQuerySyntax
from metricflow_semantics.model.semantic_manifest_lookup import SemanticManifestLookup
from metricflow_semantics.naming.naming_scheme import QueryItemNamingScheme
from metricflow_semantics.naming.object_builder_str import ObjectBuilderNameConverter
from metricflow_semantics.specs.instance_spec import InstanceSpec
from metricflow_semantics.specs.patterns.entity_link_pattern import (
    EntityLinkPattern,
    ParameterSetField,
    SpecPatternParameterSet,
)
from metricflow_semantics.specs.patterns.metric_pattern import MetricSpecPattern
from metricflow_semantics.specs.patterns.spec_pattern import SpecPattern
from metricflow_semantics.specs.patterns.typed_patterns import DimensionPattern, TimeDimensionPattern
from typing_extensions import override

from metricflow_semantic_interfaces.call_parameter_sets import JinjaCallParameterSets, ParseJinjaObjectException
from metricflow_semantic_interfaces.parsing.where_filter.jinja_object_parser import JinjaObjectParser, QueryItemLocation
from metricflow_semantic_interfaces.references import EntityReference

logger = logging.getLogger(__name__)


class ObjectBuilderNamingScheme(QueryItemNamingScheme):
    """A naming scheme using a builder syntax like Dimension('metric_time').grain('day')."""

    _NAME_REGEX = re.compile(r"\A(Dimension|TimeDimension|Entity|Metric)\(.*\)\Z")

    @override
    def input_str(self, instance_spec: InstanceSpec) -> Optional[str]:
        return ObjectBuilderNameConverter.input_str_from_spec(instance_spec)

    @override
    def spec_pattern(
        self,
        input_str: str,
        semantic_manifest_lookup: SemanticManifestLookup,
        query_item_location: QueryItemLocation = QueryItemLocation.NON_ORDER_BY,
    ) -> SpecPattern:
        invalid_input_message = (
            f"The specified input {repr(input_str)} does not match the input described by the object builder pattern."
        )
        if ObjectBuilderNamingScheme._NAME_REGEX.match(input_str) is None:
            raise InvalidQuerySyntax(invalid_input_message)
        try:
            call_parameter_sets = self._parse_call_parameter_sets(
                input_str, semantic_manifest_lookup, query_item_location
            )
        except ParseJinjaObjectException as e:
            raise InvalidQuerySyntax(
                invalid_input_message if e.reason is None else f"{invalid_input_message} {e.reason}"
            ) from e

        num_parameter_sets = (
            len(call_parameter_sets.dimension_call_parameter_sets)
            + len(call_parameter_sets.time_dimension_call_parameter_sets)
            + len(call_parameter_sets.entity_call_parameter_sets)
            + len(call_parameter_sets.metric_call_parameter_sets)
        )
        if num_parameter_sets != 1:
            raise InvalidQuerySyntax(invalid_input_message)

        for dimension_call_parameter_set in call_parameter_sets.dimension_call_parameter_sets:
            return DimensionPattern(
                SpecPatternParameterSet.from_parameters(
                    element_name=dimension_call_parameter_set.dimension_reference.element_name,
                    entity_links=dimension_call_parameter_set.entity_path,
                    fields_to_compare=(
                        ParameterSetField.ELEMENT_NAME,
                        ParameterSetField.ENTITY_LINKS,
                        ParameterSetField.DATE_PART,
                    ),
                    descending=dimension_call_parameter_set.descending,
                    role=dimension_call_parameter_set.role,
                )
            )

        for time_dimension_call_parameter_set in call_parameter_sets.time_dimension_call_parameter_sets:
            return TimeDimensionPattern(
                SpecPatternParameterSet.from_parameters(
                    element_name=time_dimension_call_parameter_set.time_dimension_reference.element_name,
                    entity_links=time_dimension_call_parameter_set.entity_path,
                    time_granularity_name=time_dimension_call_parameter_set.time_granularity_name,
                    date_part=time_dimension_call_parameter_set.date_part,
                    fields_to_compare=TimeDimensionPattern.get_fields_to_compare(
                        time_granularity_name=time_dimension_call_parameter_set.time_granularity_name,
                        date_part=time_dimension_call_parameter_set.date_part,
                    ),
                    descending=time_dimension_call_parameter_set.descending,
                    role=time_dimension_call_parameter_set.role,
                )
            )

        for entity_call_parameter_set in call_parameter_sets.entity_call_parameter_sets:
            return EntityLinkPattern(
                SpecPatternParameterSet.from_parameters(
                    element_name=entity_call_parameter_set.entity_reference.element_name,
                    entity_links=entity_call_parameter_set.entity_path,
                    fields_to_compare=(
                        ParameterSetField.ELEMENT_NAME,
                        ParameterSetField.ENTITY_LINKS,
                    ),
                    descending=entity_call_parameter_set.descending,
                )
            )

        for metric_call_parameter_set in call_parameter_sets.metric_call_parameter_sets:
            if metric_call_parameter_set.group_by:
                return EntityLinkPattern(
                    SpecPatternParameterSet.from_parameters(
                        element_name=metric_call_parameter_set.metric_reference.element_name,
                        entity_links=tuple(
                            EntityReference(element_name=group_by_ref.element_name)
                            for group_by_ref in metric_call_parameter_set.group_by
                        ),
                        fields_to_compare=(
                            ParameterSetField.ELEMENT_NAME,
                            ParameterSetField.ENTITY_LINKS,
                        ),
                        descending=metric_call_parameter_set.descending,
                    )
                )
            else:
                return MetricSpecPattern(
                    metric_reference=metric_call_parameter_set.metric_reference,
                    descending=metric_call_parameter_set.descending,
                )

        raise RuntimeError("There should have been a return associated with one of the CallParameterSets.")

    @override
    def input_str_follows_scheme(
        self,
        input_str: str,
        semantic_manifest_lookup: SemanticManifestLookup,
        query_item_location: QueryItemLocation = QueryItemLocation.NON_ORDER_BY,
    ) -> bool:
        if ObjectBuilderNamingScheme._NAME_REGEX.match(input_str) is None:
            return False
        try:
            call_parameter_sets = self._parse_call_parameter_sets(
                input_str, semantic_manifest_lookup, query_item_location
            )
        except ParseJinjaObjectException:
            return False
        return (
            len(call_parameter_sets.dimension_call_parameter_sets)
            + len(call_parameter_sets.time_dimension_call_parameter_sets)
            + len(call_parameter_sets.entity_call_parameter_sets)
            + len(call_parameter_sets.metric_call_parameter_sets)
        ) == 1

    def invalid_syntax_reason(
        self,
        input_str: str,
        semantic_manifest_lookup: SemanticManifestLookup,
        query_item_location: QueryItemLocation = QueryItemLocation.NON_ORDER_BY,
    ) -> Optional[str]:
        """Returns why the input is not valid object-builder syntax, if the input has a reason that can be acted on."""
        if ObjectBuilderNamingScheme._NAME_REGEX.match(input_str) is None:
            return None
        try:
            self._parse_call_parameter_sets(input_str, semantic_manifest_lookup, query_item_location)
        except ParseJinjaObjectException as e:
            return e.reason
        return None

    @staticmethod
    def _parse_call_parameter_sets(
        input_str: str, semantic_manifest_lookup: SemanticManifestLookup, query_item_location: QueryItemLocation
    ) -> JinjaCallParameterSets:
        return JinjaObjectParser.parse_call_parameter_sets(
            where_sql_template="{{ " + input_str + " }}",
            custom_granularity_names=semantic_manifest_lookup.semantic_model_lookup.custom_granularity_names,
            query_item_location=query_item_location,
        )

    @override
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(id()={hex(id(self))})"
