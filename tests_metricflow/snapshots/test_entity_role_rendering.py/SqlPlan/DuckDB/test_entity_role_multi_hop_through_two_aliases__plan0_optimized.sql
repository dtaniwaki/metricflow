test_name: test_entity_role_multi_hop_through_two_aliases
test_filename: test_entity_role_rendering.py
sql_engine: DuckDB
---
-- Join Standard Outputs
-- Select: ['__bookings', 'guest__home_listing__country', 'host__home_listing__country']
-- Select: ['__bookings', 'guest__home_listing__country', 'host__home_listing__country']
-- Aggregate Inputs for Simple Metrics
-- Compute Metrics via Expressions
-- Write to DataTable
WITH jso_3_cte AS (
  -- Join Standard Outputs
  SELECT
    listings_source_src_36000.country AS home_listing__country
    , users_source_src_36000.user_id AS user
  FROM ***************************.dim_role_users users_source_src_36000
  LEFT OUTER JOIN
    ***************************.dim_role_listings listings_source_src_36000
  ON
    users_source_src_36000.home_listing_id = listings_source_src_36000.listing_id
)

SELECT
  subq_32.home_listing__country AS guest__home_listing__country
  , subq_34.home_listing__country AS host__home_listing__country
  , SUM(subq_27.__bookings) AS bookings
FROM (
  -- Read Elements From Semantic Model 'bookings_source'
  -- Metric Time Dimension 'ds'
  SELECT
    guest_user_id AS guest
    , host_user_id AS host
    , 1 AS __bookings
  FROM ***************************.fct_role_bookings bookings_source_src_36000
) subq_27
LEFT OUTER JOIN (
  -- Read From CTE For node_id=jso_3
  -- Select: ['home_listing__country', 'user']
  SELECT
    jso_3_cte.user
    , home_listing__country
  FROM jso_3_cte
) subq_32
ON
  subq_27.guest = subq_32.user
LEFT OUTER JOIN (
  -- Read From CTE For node_id=jso_3
  -- Select: ['home_listing__country', 'user']
  SELECT
    jso_3_cte.user
    , home_listing__country
  FROM jso_3_cte
) subq_34
ON
  subq_27.host = subq_34.user
GROUP BY
  subq_32.home_listing__country
  , subq_34.home_listing__country
