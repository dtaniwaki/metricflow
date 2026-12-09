test_name: test_multi_hop_with_role_on_last_hop
test_filename: test_role_rendering.py
sql_engine: Postgres
---
-- Join Standard Outputs
-- Select: ['__bookings', 'guest__home_listing__grade___location']
-- Select: ['__bookings', 'guest__home_listing__grade___location']
-- Aggregate Inputs for Simple Metrics
-- Compute Metrics via Expressions
-- Write to DataTable
SELECT
  subq_27.home_listing__grade___location AS guest__home_listing__grade___location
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
  -- Select: ['home_listing__grade___location', 'user']
  SELECT
    users_source_src_36000.user_id AS user
    , subq_25.grade___location AS home_listing__grade___location
  FROM ***************************.dim_role_users users_source_src_36000
  LEFT OUTER JOIN (
    -- Read Elements From Semantic Model 'listing_scores_source'
    -- Bind Role: location
    -- Select: [
    --   'grade___location',
    --   'subject__grade___location',
    --   'listing__grade___location',
    --   'score__grade___location',
    --   'scored_at__day___location',
    --   'subject__scored_at__day___location',
    --   'listing__scored_at__day___location',
    --   'scored_at__week___location',
    --   'subject__scored_at__week___location',
    --   'listing__scored_at__week___location',
    --   'scored_at__month___location',
    --   'subject__scored_at__month___location',
    --   'listing__scored_at__month___location',
    --   'scored_at__quarter___location',
    --   'subject__scored_at__quarter___location',
    --   'listing__scored_at__quarter___location',
    --   'scored_at__year___location',
    --   'subject__scored_at__year___location',
    --   'listing__scored_at__year___location',
    --   'scored_at__extract_year___location',
    --   'subject__scored_at__extract_year___location',
    --   'listing__scored_at__extract_year___location',
    --   'scored_at__extract_quarter___location',
    --   'subject__scored_at__extract_quarter___location',
    --   'listing__scored_at__extract_quarter___location',
    --   'scored_at__extract_month___location',
    --   'subject__scored_at__extract_month___location',
    --   'listing__scored_at__extract_month___location',
    --   'scored_at__extract_day___location',
    --   'subject__scored_at__extract_day___location',
    --   'listing__scored_at__extract_day___location',
    --   'scored_at__extract_dow___location',
    --   'subject__scored_at__extract_dow___location',
    --   'listing__scored_at__extract_dow___location',
    --   'scored_at__extract_doy___location',
    --   'subject__scored_at__extract_doy___location',
    --   'listing__scored_at__extract_doy___location',
    --   'score__scored_at__day___location',
    --   'score__scored_at__week___location',
    --   'score__scored_at__month___location',
    --   'score__scored_at__quarter___location',
    --   'score__scored_at__year___location',
    --   'score__scored_at__extract_year___location',
    --   'score__scored_at__extract_quarter___location',
    --   'score__scored_at__extract_month___location',
    --   'score__scored_at__extract_day___location',
    --   'score__scored_at__extract_dow___location',
    --   'score__scored_at__extract_doy___location',
    --   'score',
    --   'subject',
    --   'listing',
    --   'score__subject',
    --   'score__listing',
    -- ]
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
