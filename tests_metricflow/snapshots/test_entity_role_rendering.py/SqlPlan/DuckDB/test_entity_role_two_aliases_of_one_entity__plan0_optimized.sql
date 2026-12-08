test_name: test_entity_role_two_aliases_of_one_entity
test_filename: test_entity_role_rendering.py
sql_engine: DuckDB
---
-- Join Standard Outputs
-- Select: ['__bookings', 'guest__home_state', 'host__home_state']
-- Select: ['__bookings', 'guest__home_state', 'host__home_state']
-- Aggregate Inputs for Simple Metrics
-- Compute Metrics via Expressions
-- Write to DataTable
WITH rss_36018_cte AS (
  -- Read Elements From Semantic Model 'users_source'
  SELECT
    home_state
    , user_id AS user
  FROM ***************************.dim_role_users users_source_src_36000
)

SELECT
  subq_14.home_state AS guest__home_state
  , subq_16.home_state AS host__home_state
  , SUM(subq_12.__bookings) AS bookings
FROM (
  -- Read Elements From Semantic Model 'bookings_source'
  -- Metric Time Dimension 'ds'
  SELECT
    guest_user_id AS guest
    , host_user_id AS host
    , 1 AS __bookings
  FROM ***************************.fct_role_bookings bookings_source_src_36000
) subq_12
LEFT OUTER JOIN (
  -- Read From CTE For node_id=rss_36018
  -- Select: ['home_state', 'user']
  SELECT
    rss_36018_cte.user
    , home_state
  FROM rss_36018_cte
) subq_14
ON
  subq_12.guest = subq_14.user
LEFT OUTER JOIN (
  -- Read From CTE For node_id=rss_36018
  -- Select: ['home_state', 'user']
  SELECT
    rss_36018_cte.user
    , home_state
  FROM rss_36018_cte
) subq_16
ON
  subq_12.host = subq_16.user
GROUP BY
  subq_14.home_state
  , subq_16.home_state
