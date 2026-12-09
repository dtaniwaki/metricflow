test_name: test_multi_hop_with_role_on_last_hop
test_filename: test_role_rendering.py
sql_engine: ClickHouse
---
SELECT
  subq_27.home_listing__grade___location AS guest__home_listing__grade___location
  , SUM(subq_21.__bookings) AS bookings
FROM (
  SELECT
    guest_user_id AS guest
    , 1 AS __bookings
  FROM ***************************.fct_role_bookings bookings_source_src_36000
) subq_21
LEFT OUTER JOIN (
  SELECT
    users_source_src_36000.user_id AS user
    , subq_25.grade___location AS home_listing__grade___location
  FROM ***************************.dim_role_users users_source_src_36000
  LEFT OUTER JOIN (
    SELECT
      listing_id AS listing
      , grade AS grade___location
    FROM ***************************.fct_role_listing_scores listing_scores_source_src_36000
    WHERE score_kind = 'location'
  ) subq_25
  ON
    users_source_src_36000.home_listing_id = subq_25.listing
) subq_27
ON
  subq_21.guest = subq_27.user
GROUP BY
  subq_27.home_listing__grade___location
SETTINGS join_use_nulls = 1
