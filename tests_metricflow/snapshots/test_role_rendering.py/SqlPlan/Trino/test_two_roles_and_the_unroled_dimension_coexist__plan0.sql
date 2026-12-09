test_name: test_two_roles_and_the_unroled_dimension_coexist
test_filename: test_role_rendering.py
sql_engine: Trino
---
-- Write to DataTable
SELECT
  subq_16.listing__grade
  , subq_16.listing__grade___cleanliness
  , subq_16.listing__grade___location
  , subq_16.bookings
FROM (
  -- Compute Metrics via Expressions
  SELECT
    subq_15.listing__grade
    , subq_15.listing__grade___cleanliness
    , subq_15.listing__grade___location
    , subq_15.__bookings AS bookings
  FROM (
    -- Aggregate Inputs for Simple Metrics
    SELECT
      subq_14.listing__grade
      , subq_14.listing__grade___cleanliness
      , subq_14.listing__grade___location
      , SUM(subq_14.__bookings) AS __bookings
    FROM (
      -- Select: ['__bookings', 'listing__grade___cleanliness', 'listing__grade___location', 'listing__grade']
      SELECT
        subq_13.listing__grade
        , subq_13.listing__grade___cleanliness
        , subq_13.listing__grade___location
        , subq_13.__bookings
      FROM (
        -- Select: ['__bookings', 'listing__grade___cleanliness', 'listing__grade___location', 'listing__grade']
        SELECT
          subq_12.listing__grade
          , subq_12.listing__grade___cleanliness
          , subq_12.listing__grade___location
          , subq_12.__bookings
        FROM (
          -- Join Standard Outputs
          SELECT
            subq_5.grade AS listing__grade
            , subq_8.grade___cleanliness AS listing__grade___cleanliness
            , subq_11.grade___location AS listing__grade___location
            , subq_3.ds__day AS ds__day
            , subq_3.ds__week AS ds__week
            , subq_3.ds__month AS ds__month
            , subq_3.ds__quarter AS ds__quarter
            , subq_3.ds__year AS ds__year
            , subq_3.ds__extract_year AS ds__extract_year
            , subq_3.ds__extract_quarter AS ds__extract_quarter
            , subq_3.ds__extract_month AS ds__extract_month
            , subq_3.ds__extract_day AS ds__extract_day
            , subq_3.ds__extract_dow AS ds__extract_dow
            , subq_3.ds__extract_doy AS ds__extract_doy
            , subq_3.booking__ds__day AS booking__ds__day
            , subq_3.booking__ds__week AS booking__ds__week
            , subq_3.booking__ds__month AS booking__ds__month
            , subq_3.booking__ds__quarter AS booking__ds__quarter
            , subq_3.booking__ds__year AS booking__ds__year
            , subq_3.booking__ds__extract_year AS booking__ds__extract_year
            , subq_3.booking__ds__extract_quarter AS booking__ds__extract_quarter
            , subq_3.booking__ds__extract_month AS booking__ds__extract_month
            , subq_3.booking__ds__extract_day AS booking__ds__extract_day
            , subq_3.booking__ds__extract_dow AS booking__ds__extract_dow
            , subq_3.booking__ds__extract_doy AS booking__ds__extract_doy
            , subq_3.metric_time__day AS metric_time__day
            , subq_3.metric_time__week AS metric_time__week
            , subq_3.metric_time__month AS metric_time__month
            , subq_3.metric_time__quarter AS metric_time__quarter
            , subq_3.metric_time__year AS metric_time__year
            , subq_3.metric_time__extract_year AS metric_time__extract_year
            , subq_3.metric_time__extract_quarter AS metric_time__extract_quarter
            , subq_3.metric_time__extract_month AS metric_time__extract_month
            , subq_3.metric_time__extract_day AS metric_time__extract_day
            , subq_3.metric_time__extract_dow AS metric_time__extract_dow
            , subq_3.metric_time__extract_doy AS metric_time__extract_doy
            , subq_3.booking AS booking
            , subq_3.guest AS guest
            , subq_3.host AS host
            , subq_3.listing AS listing
            , subq_3.booking__guest AS booking__guest
            , subq_3.booking__host AS booking__host
            , subq_3.booking__listing AS booking__listing
            , subq_3.__bookings_by_guests_in_ca AS __bookings_by_guests_in_ca
            , subq_3.__bookings_by_hosts_in_ca AS __bookings_by_hosts_in_ca
            , subq_3.__bookings AS __bookings
          FROM (
            -- Metric Time Dimension 'ds'
            SELECT
              subq_2.ds__day
              , subq_2.ds__week
              , subq_2.ds__month
              , subq_2.ds__quarter
              , subq_2.ds__year
              , subq_2.ds__extract_year
              , subq_2.ds__extract_quarter
              , subq_2.ds__extract_month
              , subq_2.ds__extract_day
              , subq_2.ds__extract_dow
              , subq_2.ds__extract_doy
              , subq_2.booking__ds__day
              , subq_2.booking__ds__week
              , subq_2.booking__ds__month
              , subq_2.booking__ds__quarter
              , subq_2.booking__ds__year
              , subq_2.booking__ds__extract_year
              , subq_2.booking__ds__extract_quarter
              , subq_2.booking__ds__extract_month
              , subq_2.booking__ds__extract_day
              , subq_2.booking__ds__extract_dow
              , subq_2.booking__ds__extract_doy
              , subq_2.ds__day AS metric_time__day
              , subq_2.ds__week AS metric_time__week
              , subq_2.ds__month AS metric_time__month
              , subq_2.ds__quarter AS metric_time__quarter
              , subq_2.ds__year AS metric_time__year
              , subq_2.ds__extract_year AS metric_time__extract_year
              , subq_2.ds__extract_quarter AS metric_time__extract_quarter
              , subq_2.ds__extract_month AS metric_time__extract_month
              , subq_2.ds__extract_day AS metric_time__extract_day
              , subq_2.ds__extract_dow AS metric_time__extract_dow
              , subq_2.ds__extract_doy AS metric_time__extract_doy
              , subq_2.booking
              , subq_2.guest
              , subq_2.host
              , subq_2.listing
              , subq_2.booking__guest
              , subq_2.booking__host
              , subq_2.booking__listing
              , subq_2.__bookings_by_guests_in_ca
              , subq_2.__bookings_by_hosts_in_ca
              , subq_2.__bookings
            FROM (
              -- Read Elements From Semantic Model 'bookings_source'
              SELECT
                1 AS __bookings_by_guests_in_ca
                , 1 AS __bookings_by_hosts_in_ca
                , 1 AS __bookings
                , DATE_TRUNC('day', bookings_source_src_36000.ds) AS ds__day
                , DATE_TRUNC('week', bookings_source_src_36000.ds) AS ds__week
                , DATE_TRUNC('month', bookings_source_src_36000.ds) AS ds__month
                , DATE_TRUNC('quarter', bookings_source_src_36000.ds) AS ds__quarter
                , DATE_TRUNC('year', bookings_source_src_36000.ds) AS ds__year
                , EXTRACT(year FROM bookings_source_src_36000.ds) AS ds__extract_year
                , EXTRACT(quarter FROM bookings_source_src_36000.ds) AS ds__extract_quarter
                , EXTRACT(month FROM bookings_source_src_36000.ds) AS ds__extract_month
                , EXTRACT(day FROM bookings_source_src_36000.ds) AS ds__extract_day
                , EXTRACT(DAY_OF_WEEK FROM bookings_source_src_36000.ds) AS ds__extract_dow
                , EXTRACT(doy FROM bookings_source_src_36000.ds) AS ds__extract_doy
                , DATE_TRUNC('day', bookings_source_src_36000.ds) AS booking__ds__day
                , DATE_TRUNC('week', bookings_source_src_36000.ds) AS booking__ds__week
                , DATE_TRUNC('month', bookings_source_src_36000.ds) AS booking__ds__month
                , DATE_TRUNC('quarter', bookings_source_src_36000.ds) AS booking__ds__quarter
                , DATE_TRUNC('year', bookings_source_src_36000.ds) AS booking__ds__year
                , EXTRACT(year FROM bookings_source_src_36000.ds) AS booking__ds__extract_year
                , EXTRACT(quarter FROM bookings_source_src_36000.ds) AS booking__ds__extract_quarter
                , EXTRACT(month FROM bookings_source_src_36000.ds) AS booking__ds__extract_month
                , EXTRACT(day FROM bookings_source_src_36000.ds) AS booking__ds__extract_day
                , EXTRACT(DAY_OF_WEEK FROM bookings_source_src_36000.ds) AS booking__ds__extract_dow
                , EXTRACT(doy FROM bookings_source_src_36000.ds) AS booking__ds__extract_doy
                , bookings_source_src_36000.booking_id AS booking
                , bookings_source_src_36000.guest_user_id AS guest
                , bookings_source_src_36000.host_user_id AS host
                , bookings_source_src_36000.listing_id AS listing
                , bookings_source_src_36000.guest_user_id AS booking__guest
                , bookings_source_src_36000.host_user_id AS booking__host
                , bookings_source_src_36000.listing_id AS booking__listing
              FROM ***************************.fct_role_bookings bookings_source_src_36000
            ) subq_2
          ) subq_3
          LEFT OUTER JOIN (
            -- Select: ['grade', 'listing']
            SELECT
              subq_4.listing
              , subq_4.grade
            FROM (
              -- Read Elements From Semantic Model 'listing_grades_source'
              SELECT
                listing_grades_source_src_36000.grade
                , listing_grades_source_src_36000.grade AS listing__grade
                , listing_grades_source_src_36000.listing_id AS listing
              FROM ***************************.dim_role_listing_grades listing_grades_source_src_36000
            ) subq_4
          ) subq_5
          ON
            subq_3.listing = subq_5.listing
          LEFT OUTER JOIN (
            -- Select: ['grade___cleanliness', 'listing']
            SELECT
              subq_7.listing
              , subq_7.grade___cleanliness
            FROM (
              -- Bind Role: cleanliness
              SELECT
                subq_6.grade AS grade___cleanliness
                , subq_6.grade AS subject__grade___cleanliness
                , subq_6.grade AS listing__grade___cleanliness
                , subq_6.score__grade AS score__grade___cleanliness
                , subq_6.scored_at__day AS scored_at__day___cleanliness
                , subq_6.scored_at__day AS subject__scored_at__day___cleanliness
                , subq_6.scored_at__day AS listing__scored_at__day___cleanliness
                , subq_6.scored_at__week AS scored_at__week___cleanliness
                , subq_6.scored_at__week AS subject__scored_at__week___cleanliness
                , subq_6.scored_at__week AS listing__scored_at__week___cleanliness
                , subq_6.scored_at__month AS scored_at__month___cleanliness
                , subq_6.scored_at__month AS subject__scored_at__month___cleanliness
                , subq_6.scored_at__month AS listing__scored_at__month___cleanliness
                , subq_6.scored_at__quarter AS scored_at__quarter___cleanliness
                , subq_6.scored_at__quarter AS subject__scored_at__quarter___cleanliness
                , subq_6.scored_at__quarter AS listing__scored_at__quarter___cleanliness
                , subq_6.scored_at__year AS scored_at__year___cleanliness
                , subq_6.scored_at__year AS subject__scored_at__year___cleanliness
                , subq_6.scored_at__year AS listing__scored_at__year___cleanliness
                , subq_6.scored_at__extract_year AS scored_at__extract_year___cleanliness
                , subq_6.scored_at__extract_year AS subject__scored_at__extract_year___cleanliness
                , subq_6.scored_at__extract_year AS listing__scored_at__extract_year___cleanliness
                , subq_6.scored_at__extract_quarter AS scored_at__extract_quarter___cleanliness
                , subq_6.scored_at__extract_quarter AS subject__scored_at__extract_quarter___cleanliness
                , subq_6.scored_at__extract_quarter AS listing__scored_at__extract_quarter___cleanliness
                , subq_6.scored_at__extract_month AS scored_at__extract_month___cleanliness
                , subq_6.scored_at__extract_month AS subject__scored_at__extract_month___cleanliness
                , subq_6.scored_at__extract_month AS listing__scored_at__extract_month___cleanliness
                , subq_6.scored_at__extract_day AS scored_at__extract_day___cleanliness
                , subq_6.scored_at__extract_day AS subject__scored_at__extract_day___cleanliness
                , subq_6.scored_at__extract_day AS listing__scored_at__extract_day___cleanliness
                , subq_6.scored_at__extract_dow AS scored_at__extract_dow___cleanliness
                , subq_6.scored_at__extract_dow AS subject__scored_at__extract_dow___cleanliness
                , subq_6.scored_at__extract_dow AS listing__scored_at__extract_dow___cleanliness
                , subq_6.scored_at__extract_doy AS scored_at__extract_doy___cleanliness
                , subq_6.scored_at__extract_doy AS subject__scored_at__extract_doy___cleanliness
                , subq_6.scored_at__extract_doy AS listing__scored_at__extract_doy___cleanliness
                , subq_6.score__scored_at__day AS score__scored_at__day___cleanliness
                , subq_6.score__scored_at__week AS score__scored_at__week___cleanliness
                , subq_6.score__scored_at__month AS score__scored_at__month___cleanliness
                , subq_6.score__scored_at__quarter AS score__scored_at__quarter___cleanliness
                , subq_6.score__scored_at__year AS score__scored_at__year___cleanliness
                , subq_6.score__scored_at__extract_year AS score__scored_at__extract_year___cleanliness
                , subq_6.score__scored_at__extract_quarter AS score__scored_at__extract_quarter___cleanliness
                , subq_6.score__scored_at__extract_month AS score__scored_at__extract_month___cleanliness
                , subq_6.score__scored_at__extract_day AS score__scored_at__extract_day___cleanliness
                , subq_6.score__scored_at__extract_dow AS score__scored_at__extract_dow___cleanliness
                , subq_6.score__scored_at__extract_doy AS score__scored_at__extract_doy___cleanliness
                , subq_6.score
                , subq_6.subject
                , subq_6.listing
                , subq_6.score__subject
                , subq_6.score__listing
              FROM (
                -- Read Elements From Semantic Model 'listing_scores_source'
                SELECT
                  listing_scores_source_src_36000.score_kind
                  , listing_scores_source_src_36000.grade
                  , DATE_TRUNC('day', listing_scores_source_src_36000.scored_at) AS scored_at__day
                  , DATE_TRUNC('week', listing_scores_source_src_36000.scored_at) AS scored_at__week
                  , DATE_TRUNC('month', listing_scores_source_src_36000.scored_at) AS scored_at__month
                  , DATE_TRUNC('quarter', listing_scores_source_src_36000.scored_at) AS scored_at__quarter
                  , DATE_TRUNC('year', listing_scores_source_src_36000.scored_at) AS scored_at__year
                  , EXTRACT(year FROM listing_scores_source_src_36000.scored_at) AS scored_at__extract_year
                  , EXTRACT(quarter FROM listing_scores_source_src_36000.scored_at) AS scored_at__extract_quarter
                  , EXTRACT(month FROM listing_scores_source_src_36000.scored_at) AS scored_at__extract_month
                  , EXTRACT(day FROM listing_scores_source_src_36000.scored_at) AS scored_at__extract_day
                  , EXTRACT(DAY_OF_WEEK FROM listing_scores_source_src_36000.scored_at) AS scored_at__extract_dow
                  , EXTRACT(doy FROM listing_scores_source_src_36000.scored_at) AS scored_at__extract_doy
                  , listing_scores_source_src_36000.score_kind AS score__score_kind
                  , listing_scores_source_src_36000.grade AS score__grade
                  , DATE_TRUNC('day', listing_scores_source_src_36000.scored_at) AS score__scored_at__day
                  , DATE_TRUNC('week', listing_scores_source_src_36000.scored_at) AS score__scored_at__week
                  , DATE_TRUNC('month', listing_scores_source_src_36000.scored_at) AS score__scored_at__month
                  , DATE_TRUNC('quarter', listing_scores_source_src_36000.scored_at) AS score__scored_at__quarter
                  , DATE_TRUNC('year', listing_scores_source_src_36000.scored_at) AS score__scored_at__year
                  , EXTRACT(year FROM listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_year
                  , EXTRACT(quarter FROM listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_quarter
                  , EXTRACT(month FROM listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_month
                  , EXTRACT(day FROM listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_day
                  , EXTRACT(DAY_OF_WEEK FROM listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_dow
                  , EXTRACT(doy FROM listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_doy
                  , listing_scores_source_src_36000.score_id AS score
                  , listing_scores_source_src_36000.subject_user_id AS subject
                  , listing_scores_source_src_36000.listing_id AS listing
                  , listing_scores_source_src_36000.subject_user_id AS score__subject
                  , listing_scores_source_src_36000.listing_id AS score__listing
                FROM ***************************.fct_role_listing_scores listing_scores_source_src_36000
              ) subq_6
              WHERE subq_6.score_kind = 'cleanliness'
            ) subq_7
          ) subq_8
          ON
            subq_3.listing = subq_8.listing
          LEFT OUTER JOIN (
            -- Select: ['grade___location', 'listing']
            SELECT
              subq_10.listing
              , subq_10.grade___location
            FROM (
              -- Bind Role: location
              SELECT
                subq_9.grade AS grade___location
                , subq_9.grade AS subject__grade___location
                , subq_9.grade AS listing__grade___location
                , subq_9.score__grade AS score__grade___location
                , subq_9.scored_at__day AS scored_at__day___location
                , subq_9.scored_at__day AS subject__scored_at__day___location
                , subq_9.scored_at__day AS listing__scored_at__day___location
                , subq_9.scored_at__week AS scored_at__week___location
                , subq_9.scored_at__week AS subject__scored_at__week___location
                , subq_9.scored_at__week AS listing__scored_at__week___location
                , subq_9.scored_at__month AS scored_at__month___location
                , subq_9.scored_at__month AS subject__scored_at__month___location
                , subq_9.scored_at__month AS listing__scored_at__month___location
                , subq_9.scored_at__quarter AS scored_at__quarter___location
                , subq_9.scored_at__quarter AS subject__scored_at__quarter___location
                , subq_9.scored_at__quarter AS listing__scored_at__quarter___location
                , subq_9.scored_at__year AS scored_at__year___location
                , subq_9.scored_at__year AS subject__scored_at__year___location
                , subq_9.scored_at__year AS listing__scored_at__year___location
                , subq_9.scored_at__extract_year AS scored_at__extract_year___location
                , subq_9.scored_at__extract_year AS subject__scored_at__extract_year___location
                , subq_9.scored_at__extract_year AS listing__scored_at__extract_year___location
                , subq_9.scored_at__extract_quarter AS scored_at__extract_quarter___location
                , subq_9.scored_at__extract_quarter AS subject__scored_at__extract_quarter___location
                , subq_9.scored_at__extract_quarter AS listing__scored_at__extract_quarter___location
                , subq_9.scored_at__extract_month AS scored_at__extract_month___location
                , subq_9.scored_at__extract_month AS subject__scored_at__extract_month___location
                , subq_9.scored_at__extract_month AS listing__scored_at__extract_month___location
                , subq_9.scored_at__extract_day AS scored_at__extract_day___location
                , subq_9.scored_at__extract_day AS subject__scored_at__extract_day___location
                , subq_9.scored_at__extract_day AS listing__scored_at__extract_day___location
                , subq_9.scored_at__extract_dow AS scored_at__extract_dow___location
                , subq_9.scored_at__extract_dow AS subject__scored_at__extract_dow___location
                , subq_9.scored_at__extract_dow AS listing__scored_at__extract_dow___location
                , subq_9.scored_at__extract_doy AS scored_at__extract_doy___location
                , subq_9.scored_at__extract_doy AS subject__scored_at__extract_doy___location
                , subq_9.scored_at__extract_doy AS listing__scored_at__extract_doy___location
                , subq_9.score__scored_at__day AS score__scored_at__day___location
                , subq_9.score__scored_at__week AS score__scored_at__week___location
                , subq_9.score__scored_at__month AS score__scored_at__month___location
                , subq_9.score__scored_at__quarter AS score__scored_at__quarter___location
                , subq_9.score__scored_at__year AS score__scored_at__year___location
                , subq_9.score__scored_at__extract_year AS score__scored_at__extract_year___location
                , subq_9.score__scored_at__extract_quarter AS score__scored_at__extract_quarter___location
                , subq_9.score__scored_at__extract_month AS score__scored_at__extract_month___location
                , subq_9.score__scored_at__extract_day AS score__scored_at__extract_day___location
                , subq_9.score__scored_at__extract_dow AS score__scored_at__extract_dow___location
                , subq_9.score__scored_at__extract_doy AS score__scored_at__extract_doy___location
                , subq_9.score
                , subq_9.subject
                , subq_9.listing
                , subq_9.score__subject
                , subq_9.score__listing
              FROM (
                -- Read Elements From Semantic Model 'listing_scores_source'
                SELECT
                  listing_scores_source_src_36000.score_kind
                  , listing_scores_source_src_36000.grade
                  , DATE_TRUNC('day', listing_scores_source_src_36000.scored_at) AS scored_at__day
                  , DATE_TRUNC('week', listing_scores_source_src_36000.scored_at) AS scored_at__week
                  , DATE_TRUNC('month', listing_scores_source_src_36000.scored_at) AS scored_at__month
                  , DATE_TRUNC('quarter', listing_scores_source_src_36000.scored_at) AS scored_at__quarter
                  , DATE_TRUNC('year', listing_scores_source_src_36000.scored_at) AS scored_at__year
                  , EXTRACT(year FROM listing_scores_source_src_36000.scored_at) AS scored_at__extract_year
                  , EXTRACT(quarter FROM listing_scores_source_src_36000.scored_at) AS scored_at__extract_quarter
                  , EXTRACT(month FROM listing_scores_source_src_36000.scored_at) AS scored_at__extract_month
                  , EXTRACT(day FROM listing_scores_source_src_36000.scored_at) AS scored_at__extract_day
                  , EXTRACT(DAY_OF_WEEK FROM listing_scores_source_src_36000.scored_at) AS scored_at__extract_dow
                  , EXTRACT(doy FROM listing_scores_source_src_36000.scored_at) AS scored_at__extract_doy
                  , listing_scores_source_src_36000.score_kind AS score__score_kind
                  , listing_scores_source_src_36000.grade AS score__grade
                  , DATE_TRUNC('day', listing_scores_source_src_36000.scored_at) AS score__scored_at__day
                  , DATE_TRUNC('week', listing_scores_source_src_36000.scored_at) AS score__scored_at__week
                  , DATE_TRUNC('month', listing_scores_source_src_36000.scored_at) AS score__scored_at__month
                  , DATE_TRUNC('quarter', listing_scores_source_src_36000.scored_at) AS score__scored_at__quarter
                  , DATE_TRUNC('year', listing_scores_source_src_36000.scored_at) AS score__scored_at__year
                  , EXTRACT(year FROM listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_year
                  , EXTRACT(quarter FROM listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_quarter
                  , EXTRACT(month FROM listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_month
                  , EXTRACT(day FROM listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_day
                  , EXTRACT(DAY_OF_WEEK FROM listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_dow
                  , EXTRACT(doy FROM listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_doy
                  , listing_scores_source_src_36000.score_id AS score
                  , listing_scores_source_src_36000.subject_user_id AS subject
                  , listing_scores_source_src_36000.listing_id AS listing
                  , listing_scores_source_src_36000.subject_user_id AS score__subject
                  , listing_scores_source_src_36000.listing_id AS score__listing
                FROM ***************************.fct_role_listing_scores listing_scores_source_src_36000
              ) subq_9
              WHERE subq_9.score_kind = 'location'
            ) subq_10
          ) subq_11
          ON
            subq_3.listing = subq_11.listing
        ) subq_12
      ) subq_13
    ) subq_14
    GROUP BY
      subq_14.listing__grade
      , subq_14.listing__grade___cleanliness
      , subq_14.listing__grade___location
  ) subq_15
) subq_16
