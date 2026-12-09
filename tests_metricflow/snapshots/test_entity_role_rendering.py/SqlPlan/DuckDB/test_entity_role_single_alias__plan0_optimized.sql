test_name: test_entity_role_single_alias
test_filename: test_entity_role_rendering.py
sql_engine: DuckDB
---
-- Join Standard Outputs
-- Select: ['__bookings', 'guest__home_state']
-- Select: ['__bookings', 'guest__home_state']
-- Aggregate Inputs for Simple Metrics
-- Compute Metrics via Expressions
-- Write to DataTable
SELECT
  users_source_src_36000.home_state AS guest__home_state
  , SUM(subq_10.__bookings) AS bookings
FROM (
  -- Read Elements From Semantic Model 'bookings_source'
  -- Metric Time Dimension 'ds'
  SELECT
    guest_user_id AS guest
    , 1 AS __bookings
  FROM ***************************.fct_role_bookings bookings_source_src_36000
) subq_10
LEFT OUTER JOIN
  ***************************.dim_role_users users_source_src_36000
ON
  subq_10.guest = users_source_src_36000.user_id
GROUP BY
  users_source_src_36000.home_state
