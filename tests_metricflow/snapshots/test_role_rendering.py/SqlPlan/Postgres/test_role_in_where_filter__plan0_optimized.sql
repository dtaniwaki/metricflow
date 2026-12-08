test_name: test_role_in_where_filter
test_filename: test_role_rendering.py
sql_engine: Postgres
---
-- Constrain Output with WHERE
-- Select: ['__bookings', 'listing__grade__cleanliness']
-- Aggregate Inputs for Simple Metrics
-- Compute Metrics via Expressions
-- Write to DataTable
SELECT
  listing__grade__cleanliness
  , SUM(bookings) AS bookings
FROM (
  -- Join Standard Outputs
  -- Select: ['__bookings', 'listing__grade__cleanliness']
  SELECT
    subq_16.grade__cleanliness AS listing__grade__cleanliness
    , subq_13.__bookings AS bookings
  FROM (
    -- Read Elements From Semantic Model 'bookings_source'
    -- Metric Time Dimension 'ds'
    SELECT
      listing_id AS listing
      , 1 AS __bookings
    FROM ***************************.fct_role_bookings bookings_source_src_36000
  ) subq_13
  LEFT OUTER JOIN (
    -- Read Elements From Semantic Model 'listing_scores_source'
    -- Bind Role: cleanliness
    -- Select: ['grade__cleanliness', 'listing']
    SELECT
      listing_id AS listing
      , grade AS grade__cleanliness
    FROM ***************************.fct_role_listing_scores listing_scores_source_src_36000
    WHERE score_kind = 'cleanliness'
  ) subq_16
  ON
    subq_13.listing = subq_16.listing
) subq_18
WHERE listing__grade__cleanliness = 'A'
GROUP BY
  listing__grade__cleanliness
