test_name: test_two_roles_and_the_unroled_dimension_coexist
test_filename: test_role_rendering.py
sql_engine: Postgres
---
-- Join Standard Outputs
-- Select: ['__bookings', 'listing__grade___cleanliness', 'listing__grade___location', 'listing__grade']
-- Select: ['__bookings', 'listing__grade___cleanliness', 'listing__grade___location', 'listing__grade']
-- Aggregate Inputs for Simple Metrics
-- Compute Metrics via Expressions
-- Write to DataTable
WITH rss_36015_cte AS (
  -- Read Elements From Semantic Model 'listing_scores_source'
  SELECT
    score_kind
    , grade
    , listing_id AS listing
  FROM ***************************.fct_role_listing_scores listing_scores_source_src_36000
)

SELECT
  subq_20.grade AS listing__grade
  , subq_23.grade___cleanliness AS listing__grade___cleanliness
  , subq_26.grade___location AS listing__grade___location
  , SUM(subq_18.__bookings) AS bookings
FROM (
  -- Read Elements From Semantic Model 'bookings_source'
  -- Metric Time Dimension 'ds'
  SELECT
    listing_id AS listing
    , 1 AS __bookings
  FROM ***************************.fct_role_bookings bookings_source_src_36000
) subq_18
LEFT OUTER JOIN (
  -- Read Elements From Semantic Model 'listing_grades_source'
  -- Select: ['grade', 'listing']
  SELECT
    listing_id AS listing
    , grade
  FROM ***************************.dim_role_listing_grades listing_grades_source_src_36000
) subq_20
ON
  subq_18.listing = subq_20.listing
LEFT OUTER JOIN (
  -- Read From CTE For node_id=rss_36015
  -- Bind Role: cleanliness
  -- Select: ['grade___cleanliness', 'listing']
  SELECT
    listing
    , grade AS grade___cleanliness
  FROM rss_36015_cte
  WHERE score_kind = 'cleanliness'
) subq_23
ON
  subq_18.listing = subq_23.listing
LEFT OUTER JOIN (
  -- Read From CTE For node_id=rss_36015
  -- Bind Role: location
  -- Select: ['grade___location', 'listing']
  SELECT
    listing
    , grade AS grade___location
  FROM rss_36015_cte
  WHERE score_kind = 'location'
) subq_26
ON
  subq_18.listing = subq_26.listing
GROUP BY
  subq_20.grade
  , subq_23.grade___cleanliness
  , subq_26.grade___location
