test_name: test_time_dimension_with_role_and_date_part
test_filename: test_role_rendering.py
sql_engine: ClickHouse
---
SELECT
  subq_15.scored_at__extract_year___cleanliness AS listing__scored_at__extract_year___cleanliness
  , SUM(subq_12.__bookings) AS bookings
FROM (
  SELECT
    listing_id AS listing
    , 1 AS __bookings
  FROM ***************************.fct_role_bookings bookings_source_src_36000
) subq_12
LEFT OUTER JOIN (
  SELECT
    toYear(scored_at) AS scored_at__extract_year___cleanliness
    , listing_id AS listing
  FROM ***************************.fct_role_listing_scores listing_scores_source_src_36000
  WHERE score_kind = 'cleanliness'
) subq_15
ON
  subq_12.listing = subq_15.listing
GROUP BY
  subq_15.scored_at__extract_year___cleanliness
SETTINGS join_use_nulls = 1
