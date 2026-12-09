test_name: test_two_metrics_with_the_same_role
test_filename: test_role_rendering.py
sql_engine: ClickHouse
---
WITH rb_0_cte AS (
  SELECT
    grade AS grade___cleanliness
    , listing_id AS listing
  FROM ***************************.fct_role_listing_scores listing_scores_source_src_36000
  WHERE score_kind = 'cleanliness'
)

SELECT
  COALESCE(subq_30.listing__grade___cleanliness, subq_39.listing__grade___cleanliness) AS listing__grade___cleanliness
  , MAX(subq_30.bookings) AS bookings
  , MAX(subq_39.views) AS views
FROM (
  SELECT
    rb_0_cte.grade___cleanliness AS listing__grade___cleanliness
    , SUM(subq_22.__bookings) AS bookings
  FROM (
    SELECT
      listing_id AS listing
      , 1 AS __bookings
    FROM ***************************.fct_role_bookings bookings_source_src_36000
  ) subq_22
  LEFT OUTER JOIN
    rb_0_cte
  ON
    subq_22.listing = rb_0_cte.listing
  GROUP BY
    rb_0_cte.grade___cleanliness
) subq_30
FULL OUTER JOIN (
  SELECT
    rb_0_cte.grade___cleanliness AS listing__grade___cleanliness
    , SUM(subq_32.__views) AS views
  FROM (
    SELECT
      listing_id AS listing
      , 1 AS __views
    FROM ***************************.fct_role_listing_views listing_views_source_src_36000
  ) subq_32
  LEFT OUTER JOIN
    rb_0_cte
  ON
    subq_32.listing = rb_0_cte.listing
  GROUP BY
    rb_0_cte.grade___cleanliness
) subq_39
ON
  subq_30.listing__grade___cleanliness = subq_39.listing__grade___cleanliness
GROUP BY
  COALESCE(subq_30.listing__grade___cleanliness, subq_39.listing__grade___cleanliness)
SETTINGS join_use_nulls = 1
