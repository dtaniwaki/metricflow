test_name: test_entity_role_multi_hop_through_alias
test_filename: test_entity_role_rendering.py
sql_engine: DuckDB
---
-- Join Standard Outputs
-- Select: ['__bookings', 'guest__home_listing__country']
-- Select: ['__bookings', 'guest__home_listing__country']
-- Aggregate Inputs for Simple Metrics
-- Compute Metrics via Expressions
-- Write to DataTable
SELECT
  subq_24.home_listing__country AS guest__home_listing__country
  , SUM(subq_19.__bookings) AS bookings
FROM (
  -- Read Elements From Semantic Model 'bookings_source'
  -- Metric Time Dimension 'ds'
  SELECT
    guest_user_id AS guest
    , 1 AS __bookings
  FROM ***************************.fct_role_bookings bookings_source_src_36000
) subq_19
LEFT OUTER JOIN (
  -- Join Standard Outputs
  -- Select: ['home_listing__country', 'user']
  SELECT
    users_source_src_36000.user_id AS user
    , listings_source_src_36000.country AS home_listing__country
  FROM ***************************.dim_role_users users_source_src_36000
  LEFT OUTER JOIN
    ***************************.dim_role_listings listings_source_src_36000
  ON
    users_source_src_36000.home_listing_id = listings_source_src_36000.listing_id
) subq_24
ON
  subq_19.guest = subq_24.user
GROUP BY
  subq_24.home_listing__country
