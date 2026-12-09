test_name: test_one_role_in_group_by
test_filename: test_role_rendering.py
sql_engine: Postgres
---
-- Join Standard Outputs
-- Select: ['__bookings', 'listing__grade___cleanliness']
-- Select: ['__bookings', 'listing__grade___cleanliness']
-- Aggregate Inputs for Simple Metrics
-- Compute Metrics via Expressions
-- Write to DataTable
SELECT
  subq_15.grade___cleanliness AS listing__grade___cleanliness
  , SUM(subq_12.__bookings) AS bookings
FROM (
  -- Read Elements From Semantic Model 'bookings_source'
  -- Metric Time Dimension 'ds'
  SELECT
    listing_id AS listing
    , 1 AS __bookings
  FROM ***************************.fct_role_bookings bookings_source_src_36000
) subq_12
LEFT OUTER JOIN (
  -- Read Elements From Semantic Model 'listing_scores_source'
  -- Bind Role: cleanliness
  -- Select: ['grade___cleanliness', 'listing']
  SELECT
    listing_id AS listing
    , grade AS grade___cleanliness
  FROM ***************************.fct_role_listing_scores listing_scores_source_src_36000
  WHERE score_kind = 'cleanliness'
) subq_15
ON
  subq_12.listing = subq_15.listing
GROUP BY
  subq_15.grade___cleanliness
