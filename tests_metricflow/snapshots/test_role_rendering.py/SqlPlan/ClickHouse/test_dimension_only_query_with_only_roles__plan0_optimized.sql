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
  subq_11.listing__grade___cleanliness AS listing__grade___cleanliness
  , subq_14.grade___location AS listing__grade___location
FROM (
  SELECT
    grade AS listing__grade___cleanliness
    , listing
  FROM rss_36015_cte
  WHERE score_kind = 'cleanliness'
) subq_11
FULL OUTER JOIN (
  SELECT
    listing
    , grade AS grade___location
  FROM rss_36015_cte
  WHERE score_kind = 'location'
) subq_14
ON
  subq_11.listing = subq_14.listing
GROUP BY
  subq_11.listing__grade___cleanliness
  , subq_14.grade___location
SETTINGS join_use_nulls = 1
