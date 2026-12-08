test_name: test_role_in_where_filter
test_filename: test_role_rendering.py
sql_engine: ClickHouse
---
SELECT
  listing__grade__cleanliness
  , SUM(__bookings) AS bookings
FROM (
  SELECT
    bookings AS __bookings
    , listing__grade__cleanliness
  FROM (
    SELECT
      subq_16.grade__cleanliness AS listing__grade__cleanliness
      , subq_13.__bookings AS bookings
    FROM (
      SELECT
        listing_id AS listing
        , 1 AS __bookings
      FROM ***************************.fct_role_bookings bookings_source_src_36000
    ) subq_13
    LEFT OUTER JOIN (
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
) subq_19
GROUP BY
  listing__grade__cleanliness
SETTINGS join_use_nulls = 1
