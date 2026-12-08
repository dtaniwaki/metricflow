test_name: test_multi_hop_with_role_on_last_hop
test_filename: test_role_rendering.py
sql_engine: Postgres
---
-- Join Standard Outputs
-- Select: ['__bookings', 'guest__home_listing__grade__location']
-- Select: ['__bookings', 'guest__home_listing__grade__location']
-- Aggregate Inputs for Simple Metrics
-- Compute Metrics via Expressions
-- Write to DataTable
SELECT
  subq_27.home_listing__grade__location AS guest__home_listing__grade__location
  , SUM(subq_21.__bookings) AS bookings
FROM (
  -- Read Elements From Semantic Model 'bookings_source'
  -- Metric Time Dimension 'ds'
  SELECT
    guest_user_id AS guest
    , 1 AS __bookings
  FROM ***************************.fct_role_bookings bookings_source_src_36000
) subq_21
LEFT OUTER JOIN (
  -- Join Standard Outputs
  -- Select: ['home_listing__grade__location', 'user']
  SELECT
    users_source_src_36000.user_id AS user
    , subq_25.grade__location AS home_listing__grade__location
  FROM ***************************.dim_role_users users_source_src_36000
  LEFT OUTER JOIN (
    -- Read Elements From Semantic Model 'listing_scores_source'
    -- Bind Role: location
    -- Select: [
    --   'grade__location',
    --   'subject__grade__location',
    --   'listing__grade__location',
    --   'score__grade__location',
    --   'scored_at__day__location',
    --   'subject__scored_at__day__location',
    --   'listing__scored_at__day__location',
    --   'scored_at__week__location',
    --   'subject__scored_at__week__location',
    --   'listing__scored_at__week__location',
    --   'scored_at__month__location',
    --   'subject__scored_at__month__location',
    --   'listing__scored_at__month__location',
    --   'scored_at__quarter__location',
    --   'subject__scored_at__quarter__location',
    --   'listing__scored_at__quarter__location',
    --   'scored_at__year__location',
    --   'subject__scored_at__year__location',
    --   'listing__scored_at__year__location',
    --   'scored_at__extract_year__location',
    --   'subject__scored_at__extract_year__location',
    --   'listing__scored_at__extract_year__location',
    --   'scored_at__extract_quarter__location',
    --   'subject__scored_at__extract_quarter__location',
    --   'listing__scored_at__extract_quarter__location',
    --   'scored_at__extract_month__location',
    --   'subject__scored_at__extract_month__location',
    --   'listing__scored_at__extract_month__location',
    --   'scored_at__extract_day__location',
    --   'subject__scored_at__extract_day__location',
    --   'listing__scored_at__extract_day__location',
    --   'scored_at__extract_dow__location',
    --   'subject__scored_at__extract_dow__location',
    --   'listing__scored_at__extract_dow__location',
    --   'scored_at__extract_doy__location',
    --   'subject__scored_at__extract_doy__location',
    --   'listing__scored_at__extract_doy__location',
    --   'score__scored_at__day__location',
    --   'score__scored_at__week__location',
    --   'score__scored_at__month__location',
    --   'score__scored_at__quarter__location',
    --   'score__scored_at__year__location',
    --   'score__scored_at__extract_year__location',
    --   'score__scored_at__extract_quarter__location',
    --   'score__scored_at__extract_month__location',
    --   'score__scored_at__extract_day__location',
    --   'score__scored_at__extract_dow__location',
    --   'score__scored_at__extract_doy__location',
    --   'score',
    --   'subject',
    --   'listing',
    --   'score__subject',
    --   'score__listing',
    -- ]
    SELECT
      listing_id AS listing
      , grade AS grade__location
    FROM ***************************.fct_role_listing_scores listing_scores_source_src_36000
    WHERE score_kind = 'location'
  ) subq_25
  ON
    users_source_src_36000.home_listing_id = subq_25.listing
) subq_27
ON
  subq_21.guest = subq_27.user
GROUP BY
  subq_27.home_listing__grade__location
