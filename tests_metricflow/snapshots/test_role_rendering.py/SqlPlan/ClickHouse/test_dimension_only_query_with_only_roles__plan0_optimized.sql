test_name: test_dimension_only_query_with_only_roles
test_filename: test_role_rendering.py
sql_engine: ClickHouse
---
WITH rss_36015_cte AS (
  SELECT
    score_kind
    , grade
    , listing_id AS listing
  FROM ***************************.fct_role_listing_scores listing_scores_source_src_36000
)

SELECT
  subq_11.listing__grade__cleanliness AS listing__grade__cleanliness
  , subq_14.grade__location AS listing__grade__location
FROM (
  SELECT
    grade AS listing__grade__cleanliness
    , listing
  FROM rss_36015_cte
  WHERE score_kind = 'cleanliness'
) subq_11
LEFT OUTER JOIN (
  SELECT
    listing
    , grade AS grade__location
  FROM rss_36015_cte
  WHERE score_kind = 'location'
) subq_14
ON
  subq_11.listing = subq_14.listing
GROUP BY
  subq_11.listing__grade__cleanliness
  , subq_14.grade__location
SETTINGS join_use_nulls = 1
