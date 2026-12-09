# Custom Build

Base: v0.214.0
Date: 2026-12-09

## Included PRs

- https://github.com/dbt-labs/metricflow/pull/2143 — Add dimension hierarchies to semantic models
- https://github.com/dbt-labs/metricflow/pull/2150 — Add exclude_dimensions to ratio and derived metric inputs
- https://github.com/dtaniwaki/metricflow/pull/1 — Add MetricLookup.get_aggregation_time_dimension_specs_by_simple_metric
- https://github.com/dtaniwaki/metricflow/pull/2 — Resolve dimension names joined through entity links in queries without metrics
- https://github.com/dtaniwaki/metricflow/pull/3 — Add sort_by and label_by to dimensions
- https://github.com/dtaniwaki/metricflow/pull/4 — Add descendant_of to dimensions in where filters
- https://github.com/dtaniwaki/metricflow/pull/5 — Allow descendant_of on Athena and Trino
- https://github.com/dtaniwaki/metricflow/pull/7 — refactor: share the entity join validity rule between the semantic graph and the dataflow plan
- https://github.com/dtaniwaki/metricflow/pull/8 — fix: escape string literals per SQL dialect
- https://github.com/dtaniwaki/metricflow/pull/9 — fix: raise the intended error when annotated specs cannot be merged
- https://github.com/dtaniwaki/metricflow/pull/10 — feat: entity roles (join entities by declared identity)
- https://github.com/dtaniwaki/metricflow/pull/11 — feat: key roles (join one semantic model once per key value)

PR 5 is based on PR 4, PR 10 on PR 7, and PR 11 on PR 10. PR 11 also contains the fix of PR 9; both merge as the same change.

## Conflict Resolutions

- `metricflow_semantics/model/semantics/metric_lookup.py`: PR 2150 added `Optional` and PR 1 added `MappingProxyType` / `Mapping` to the same `typing` import block; both are kept (manual, recorded by rerere). PR 11 adds `AnnotatedSpec` to the `linkable_element_set_base` import next to PR 2150's `excluded_dimensions` import; both are kept (manual).
- `metricflow/converters/converter_issues.py`: PR 3, the hierarchies PR, PR 10 and PR 11 each added a `ConverterIssueType` member; all are kept (rerere for PR 3, manual for PR 10 and PR 11).
- `metricflow/converters/msi_to_osi.py`: the hierarchy, entity identity and role key issues are emitted in the same per-semantic-model loop, followed by PR 3's dimension loop (manual).
- `tests_metricflow_semantic_interfaces/osi/test_msi_to_osi.py`: each PR added a converter issue test at the same place; all are kept (rerere for PR 3, manual for PR 10 and PR 11).
- `metricflow_semantics/errors/error_classes.py`: PR 2150 and PR 4 each added error classes after `InvalidQueryException`; all three (`InvalidExcludedFilterError`, `UnmatchedExcludeDimensionsError`, `InvalidDescendantOfError`) are kept, each with its own body (rerere).
- `tests_metricflow/fixtures/manifest_fixtures.py`: PR 3 and PR 4 each used id number block 13 for their test manifest; the hierarchy manifest of PR 4 moves to block 14 (rerere). Each PR on its own is unaffected.
- `metricflow_semantic_interfaces/validations/semantic_manifest_validator.py`: the hierarchies rule and PR 10's entity identity rules are all imported and registered (manual).
- `tests_metricflow_semantic_interfaces/parsing/test_semantic_model_parsing.py`, `tests_metricflow_semantic_interfaces/parsing/test_where_filter_parsing.py`: tests added at the same place by the hierarchies PR, PR 4, PR 10 and PR 11 are all kept (manual).
- `metricflow_semantic_interfaces/protocols/semantic_model.py`, `metricflow_semantic_interfaces/parsing/schemas.py`, `metricflow_semantics/model/semantics/semantic_model_lookup.py`: `hierarchies` and `role_key` are both kept in the protocol, the JSON schema and the lookup (manual).
- `metricflow_semantic_interfaces/parsing/generated_json_schemas/default_explicit_schema.json`: regenerated with `generate_json_schema_file.py` instead of merged.
- `metricflow_semantic_interfaces/call_parameter_sets.py`, `metricflow_semantic_interfaces/parsing/text_input/ti_description.py`, `metricflow_semantic_interfaces/parsing/where_filter/jinja_object_parser.py`, `metricflow_semantic_interfaces/parsing/where_filter/parameter_set_factory.py`, `metricflow_semantics/specs/where_filter/where_filter_dimension.py`: PR 4's `descendant_of_value` and PR 11's `role` are both carried on every item description, call parameter set and `WhereFilterDimension` copy, including `date_part()` and `descendant_of()`. In `create_metric`, PR 4's `is not QueryItemLocation.ORDER_BY` condition is kept with PR 11's `_syntax_error` (manual).
- `metricflow/plan_conversion/to_sql_plan/dataflow_to_subquery.py`: PR 2150's `MetricLookup` import and PR 11's `EntityJoinValidator` import are both kept (manual).

No post-merge fixes were needed.

## Verification

Run on the merged result, one test tree at a time:

- `tests_metricflow_semantics`: 584 passed, 2 skipped (run without xdist; `test_sequential_id_generator_in_threads` fails under `-n`).
- `tests_metricflow_semantic_interfaces`: 671 passed, 2 skipped.
- `tests_metricflow`: 1512 passed, 68 skipped.
- `make lint` passes.
