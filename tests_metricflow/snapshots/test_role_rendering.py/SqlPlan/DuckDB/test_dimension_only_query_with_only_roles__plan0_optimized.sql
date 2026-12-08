test_name: test_dimension_only_query_with_only_roles
test_filename: test_role_rendering.py
sql_engine: DuckDB
---
-- Join Standard Outputs
-- Select: ['listing__grade__cleanliness', 'listing__grade__location']
-- Select: ['listing__grade__cleanliness', 'listing__grade__location']
-- Write to DataTable
WITH rss_36015_cte AS (
  -- Read Elements From Semantic Model 'listing_scores_source'
  SELECT
    score_kind
    , grade
    , listing_id AS listing
  FROM ***************************.fct_role_listing_scores listing_scores_source_src_36000
)

, rb_0_cte AS (
  -- Read From CTE For node_id=rss_36015
  -- Bind Role: cleanliness
  SELECT
    grade AS grade__cleanliness
    , listing
  FROM rss_36015_cte
  WHERE score_kind = 'cleanliness'
)

SELECT
  subq_15.grade__cleanliness AS listing__grade__cleanliness
  , subq_18.grade__location AS listing__grade__location
FROM (
  -- Read From CTE For node_id=rb_0
  SELECT
    listing
  FROM rb_0_cte
) subq_13
LEFT OUTER JOIN (
  -- Read From CTE For node_id=rb_0
  -- Select: ['grade__cleanliness', 'listing']
  SELECT
    listing
    , grade__cleanliness
  FROM rb_0_cte
) subq_15
ON
  subq_13.listing = subq_15.listing
LEFT OUTER JOIN (
  -- Read From CTE For node_id=rss_36015
  -- Bind Role: location
  -- Select: ['grade__location', 'listing']
  SELECT
    listing
    , grade AS grade__location
  FROM rss_36015_cte
  WHERE score_kind = 'location'
) subq_18
ON
  subq_13.listing = subq_18.listing
GROUP BY
  subq_15.grade__cleanliness
  , subq_18.grade__location
