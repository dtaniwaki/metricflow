test_name: test_entity_role_composed_with_key_role
test_filename: test_role_rendering.py
sql_engine: Postgres
---
-- Join Standard Outputs
-- Select: ['__bookings', 'guest__grade___cleanliness', 'host__grade___cleanliness']
-- Select: ['__bookings', 'guest__grade___cleanliness', 'host__grade___cleanliness']
-- Aggregate Inputs for Simple Metrics
-- Compute Metrics via Expressions
-- Write to DataTable
WITH rb_0_cte AS (
  -- Read Elements From Semantic Model 'listing_scores_source'
  -- Bind Role: cleanliness
  SELECT
    grade AS grade___cleanliness
    , subject_user_id AS subject
  FROM ***************************.fct_role_listing_scores listing_scores_source_src_36000
  WHERE score_kind = 'cleanliness'
)

SELECT
  subq_17.grade___cleanliness AS guest__grade___cleanliness
  , subq_19.grade___cleanliness AS host__grade___cleanliness
  , SUM(subq_14.__bookings) AS bookings
FROM (
  -- Read Elements From Semantic Model 'bookings_source'
  -- Metric Time Dimension 'ds'
  SELECT
    guest_user_id AS guest
    , host_user_id AS host
    , 1 AS __bookings
  FROM ***************************.fct_role_bookings bookings_source_src_36000
) subq_14
LEFT OUTER JOIN (
  -- Read From CTE For node_id=rb_0
  -- Select: ['grade___cleanliness', 'subject']
  SELECT
    subject
    , grade___cleanliness
  FROM rb_0_cte
) subq_17
ON
  subq_14.guest = subq_17.subject
LEFT OUTER JOIN (
  -- Read From CTE For node_id=rb_0
  -- Select: ['grade___cleanliness', 'subject']
  SELECT
    subject
    , grade___cleanliness
  FROM rb_0_cte
) subq_19
ON
  subq_14.host = subq_19.subject
GROUP BY
  subq_17.grade___cleanliness
  , subq_19.grade___cleanliness
