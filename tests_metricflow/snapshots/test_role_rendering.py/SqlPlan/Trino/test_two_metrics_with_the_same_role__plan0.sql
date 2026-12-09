test_name: test_two_metrics_with_the_same_role
test_filename: test_role_rendering.py
sql_engine: Trino
---
-- Write to DataTable
SELECT
  subq_20.listing__grade___cleanliness
  , subq_20.bookings
  , subq_20.views
FROM (
  -- Combine Aggregated Outputs
  SELECT
    COALESCE(subq_10.listing__grade___cleanliness, subq_19.listing__grade___cleanliness) AS listing__grade___cleanliness
    , MAX(subq_10.bookings) AS bookings
    , MAX(subq_19.views) AS views
  FROM (
    -- Compute Metrics via Expressions
    SELECT
      subq_9.listing__grade___cleanliness
      , subq_9.__bookings AS bookings
    FROM (
      -- Aggregate Inputs for Simple Metrics
      SELECT
        subq_8.listing__grade___cleanliness
        , SUM(subq_8.__bookings) AS __bookings
      FROM (
        -- Select: ['__bookings', 'listing__grade___cleanliness']
        SELECT
          subq_7.listing__grade___cleanliness
          , subq_7.__bookings
        FROM (
          -- Select: ['__bookings', 'listing__grade___cleanliness']
          SELECT
            subq_6.listing__grade___cleanliness
            , subq_6.__bookings
          FROM (
            -- Join Standard Outputs
            SELECT
              subq_5.grade___cleanliness AS listing__grade___cleanliness
              , subq_2.ds__day AS ds__day
              , subq_2.ds__week AS ds__week
              , subq_2.ds__month AS ds__month
              , subq_2.ds__quarter AS ds__quarter
              , subq_2.ds__year AS ds__year
              , subq_2.ds__extract_year AS ds__extract_year
              , subq_2.ds__extract_quarter AS ds__extract_quarter
              , subq_2.ds__extract_month AS ds__extract_month
              , subq_2.ds__extract_day AS ds__extract_day
              , subq_2.ds__extract_dow AS ds__extract_dow
              , subq_2.ds__extract_doy AS ds__extract_doy
              , subq_2.booking__ds__day AS booking__ds__day
              , subq_2.booking__ds__week AS booking__ds__week
              , subq_2.booking__ds__month AS booking__ds__month
              , subq_2.booking__ds__quarter AS booking__ds__quarter
              , subq_2.booking__ds__year AS booking__ds__year
              , subq_2.booking__ds__extract_year AS booking__ds__extract_year
              , subq_2.booking__ds__extract_quarter AS booking__ds__extract_quarter
              , subq_2.booking__ds__extract_month AS booking__ds__extract_month
              , subq_2.booking__ds__extract_day AS booking__ds__extract_day
              , subq_2.booking__ds__extract_dow AS booking__ds__extract_dow
              , subq_2.booking__ds__extract_doy AS booking__ds__extract_doy
              , subq_2.metric_time__day AS metric_time__day
              , subq_2.metric_time__week AS metric_time__week
              , subq_2.metric_time__month AS metric_time__month
              , subq_2.metric_time__quarter AS metric_time__quarter
              , subq_2.metric_time__year AS metric_time__year
              , subq_2.metric_time__extract_year AS metric_time__extract_year
              , subq_2.metric_time__extract_quarter AS metric_time__extract_quarter
              , subq_2.metric_time__extract_month AS metric_time__extract_month
              , subq_2.metric_time__extract_day AS metric_time__extract_day
              , subq_2.metric_time__extract_dow AS metric_time__extract_dow
              , subq_2.metric_time__extract_doy AS metric_time__extract_doy
              , subq_2.booking AS booking
              , subq_2.guest AS guest
              , subq_2.host AS host
              , subq_2.listing AS listing
              , subq_2.booking__guest AS booking__guest
              , subq_2.booking__host AS booking__host
              , subq_2.booking__listing AS booking__listing
              , subq_2.__bookings_by_guests_in_ca AS __bookings_by_guests_in_ca
              , subq_2.__bookings_by_hosts_in_ca AS __bookings_by_hosts_in_ca
              , subq_2.__bookings AS __bookings
            FROM (
              -- Metric Time Dimension 'ds'
              SELECT
                subq_1.ds__day
                , subq_1.ds__week
                , subq_1.ds__month
                , subq_1.ds__quarter
                , subq_1.ds__year
                , subq_1.ds__extract_year
                , subq_1.ds__extract_quarter
                , subq_1.ds__extract_month
                , subq_1.ds__extract_day
                , subq_1.ds__extract_dow
                , subq_1.ds__extract_doy
                , subq_1.booking__ds__day
                , subq_1.booking__ds__week
                , subq_1.booking__ds__month
                , subq_1.booking__ds__quarter
                , subq_1.booking__ds__year
                , subq_1.booking__ds__extract_year
                , subq_1.booking__ds__extract_quarter
                , subq_1.booking__ds__extract_month
                , subq_1.booking__ds__extract_day
                , subq_1.booking__ds__extract_dow
                , subq_1.booking__ds__extract_doy
                , subq_1.ds__day AS metric_time__day
                , subq_1.ds__week AS metric_time__week
                , subq_1.ds__month AS metric_time__month
                , subq_1.ds__quarter AS metric_time__quarter
                , subq_1.ds__year AS metric_time__year
                , subq_1.ds__extract_year AS metric_time__extract_year
                , subq_1.ds__extract_quarter AS metric_time__extract_quarter
                , subq_1.ds__extract_month AS metric_time__extract_month
                , subq_1.ds__extract_day AS metric_time__extract_day
                , subq_1.ds__extract_dow AS metric_time__extract_dow
                , subq_1.ds__extract_doy AS metric_time__extract_doy
                , subq_1.booking
                , subq_1.guest
                , subq_1.host
                , subq_1.listing
                , subq_1.booking__guest
                , subq_1.booking__host
                , subq_1.booking__listing
                , subq_1.__bookings_by_guests_in_ca
                , subq_1.__bookings_by_hosts_in_ca
                , subq_1.__bookings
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
              ) subq_1
            ) subq_2
            LEFT OUTER JOIN (
              -- Select: ['grade___cleanliness', 'listing']
              SELECT
                subq_4.listing
                , subq_4.grade___cleanliness
              FROM (
                -- Bind Role: cleanliness
                SELECT
                  subq_3.grade AS grade___cleanliness
                  , subq_3.grade AS subject__grade___cleanliness
                  , subq_3.grade AS listing__grade___cleanliness
                  , subq_3.score__grade AS score__grade___cleanliness
                  , subq_3.scored_at__day AS scored_at__day___cleanliness
                  , subq_3.scored_at__day AS subject__scored_at__day___cleanliness
                  , subq_3.scored_at__day AS listing__scored_at__day___cleanliness
                  , subq_3.scored_at__week AS scored_at__week___cleanliness
                  , subq_3.scored_at__week AS subject__scored_at__week___cleanliness
                  , subq_3.scored_at__week AS listing__scored_at__week___cleanliness
                  , subq_3.scored_at__month AS scored_at__month___cleanliness
                  , subq_3.scored_at__month AS subject__scored_at__month___cleanliness
                  , subq_3.scored_at__month AS listing__scored_at__month___cleanliness
                  , subq_3.scored_at__quarter AS scored_at__quarter___cleanliness
                  , subq_3.scored_at__quarter AS subject__scored_at__quarter___cleanliness
                  , subq_3.scored_at__quarter AS listing__scored_at__quarter___cleanliness
                  , subq_3.scored_at__year AS scored_at__year___cleanliness
                  , subq_3.scored_at__year AS subject__scored_at__year___cleanliness
                  , subq_3.scored_at__year AS listing__scored_at__year___cleanliness
                  , subq_3.scored_at__extract_year AS scored_at__extract_year___cleanliness
                  , subq_3.scored_at__extract_year AS subject__scored_at__extract_year___cleanliness
                  , subq_3.scored_at__extract_year AS listing__scored_at__extract_year___cleanliness
                  , subq_3.scored_at__extract_quarter AS scored_at__extract_quarter___cleanliness
                  , subq_3.scored_at__extract_quarter AS subject__scored_at__extract_quarter___cleanliness
                  , subq_3.scored_at__extract_quarter AS listing__scored_at__extract_quarter___cleanliness
                  , subq_3.scored_at__extract_month AS scored_at__extract_month___cleanliness
                  , subq_3.scored_at__extract_month AS subject__scored_at__extract_month___cleanliness
                  , subq_3.scored_at__extract_month AS listing__scored_at__extract_month___cleanliness
                  , subq_3.scored_at__extract_day AS scored_at__extract_day___cleanliness
                  , subq_3.scored_at__extract_day AS subject__scored_at__extract_day___cleanliness
                  , subq_3.scored_at__extract_day AS listing__scored_at__extract_day___cleanliness
                  , subq_3.scored_at__extract_dow AS scored_at__extract_dow___cleanliness
                  , subq_3.scored_at__extract_dow AS subject__scored_at__extract_dow___cleanliness
                  , subq_3.scored_at__extract_dow AS listing__scored_at__extract_dow___cleanliness
                  , subq_3.scored_at__extract_doy AS scored_at__extract_doy___cleanliness
                  , subq_3.scored_at__extract_doy AS subject__scored_at__extract_doy___cleanliness
                  , subq_3.scored_at__extract_doy AS listing__scored_at__extract_doy___cleanliness
                  , subq_3.score__scored_at__day AS score__scored_at__day___cleanliness
                  , subq_3.score__scored_at__week AS score__scored_at__week___cleanliness
                  , subq_3.score__scored_at__month AS score__scored_at__month___cleanliness
                  , subq_3.score__scored_at__quarter AS score__scored_at__quarter___cleanliness
                  , subq_3.score__scored_at__year AS score__scored_at__year___cleanliness
                  , subq_3.score__scored_at__extract_year AS score__scored_at__extract_year___cleanliness
                  , subq_3.score__scored_at__extract_quarter AS score__scored_at__extract_quarter___cleanliness
                  , subq_3.score__scored_at__extract_month AS score__scored_at__extract_month___cleanliness
                  , subq_3.score__scored_at__extract_day AS score__scored_at__extract_day___cleanliness
                  , subq_3.score__scored_at__extract_dow AS score__scored_at__extract_dow___cleanliness
                  , subq_3.score__scored_at__extract_doy AS score__scored_at__extract_doy___cleanliness
                  , subq_3.score
                  , subq_3.subject
                  , subq_3.listing
                  , subq_3.score__subject
                  , subq_3.score__listing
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
                ) subq_3
                WHERE subq_3.score_kind = 'cleanliness'
              ) subq_4
            ) subq_5
            ON
              subq_2.listing = subq_5.listing
          ) subq_6
        ) subq_7
      ) subq_8
      GROUP BY
        subq_8.listing__grade___cleanliness
    ) subq_9
  ) subq_10
  FULL OUTER JOIN (
    -- Compute Metrics via Expressions
    SELECT
      subq_18.listing__grade___cleanliness
      , subq_18.__views AS views
    FROM (
      -- Aggregate Inputs for Simple Metrics
      SELECT
        subq_17.listing__grade___cleanliness
        , SUM(subq_17.__views) AS __views
      FROM (
        -- Select: ['__views', 'listing__grade___cleanliness']
        SELECT
          subq_16.listing__grade___cleanliness
          , subq_16.__views
        FROM (
          -- Select: ['__views', 'listing__grade___cleanliness']
          SELECT
            subq_15.listing__grade___cleanliness
            , subq_15.__views
          FROM (
            -- Join Standard Outputs
            SELECT
              subq_14.grade___cleanliness AS listing__grade___cleanliness
              , subq_12.viewed_at__day AS viewed_at__day
              , subq_12.viewed_at__week AS viewed_at__week
              , subq_12.viewed_at__month AS viewed_at__month
              , subq_12.viewed_at__quarter AS viewed_at__quarter
              , subq_12.viewed_at__year AS viewed_at__year
              , subq_12.viewed_at__extract_year AS viewed_at__extract_year
              , subq_12.viewed_at__extract_quarter AS viewed_at__extract_quarter
              , subq_12.viewed_at__extract_month AS viewed_at__extract_month
              , subq_12.viewed_at__extract_day AS viewed_at__extract_day
              , subq_12.viewed_at__extract_dow AS viewed_at__extract_dow
              , subq_12.viewed_at__extract_doy AS viewed_at__extract_doy
              , subq_12.view__viewed_at__day AS view__viewed_at__day
              , subq_12.view__viewed_at__week AS view__viewed_at__week
              , subq_12.view__viewed_at__month AS view__viewed_at__month
              , subq_12.view__viewed_at__quarter AS view__viewed_at__quarter
              , subq_12.view__viewed_at__year AS view__viewed_at__year
              , subq_12.view__viewed_at__extract_year AS view__viewed_at__extract_year
              , subq_12.view__viewed_at__extract_quarter AS view__viewed_at__extract_quarter
              , subq_12.view__viewed_at__extract_month AS view__viewed_at__extract_month
              , subq_12.view__viewed_at__extract_day AS view__viewed_at__extract_day
              , subq_12.view__viewed_at__extract_dow AS view__viewed_at__extract_dow
              , subq_12.view__viewed_at__extract_doy AS view__viewed_at__extract_doy
              , subq_12.metric_time__day AS metric_time__day
              , subq_12.metric_time__week AS metric_time__week
              , subq_12.metric_time__month AS metric_time__month
              , subq_12.metric_time__quarter AS metric_time__quarter
              , subq_12.metric_time__year AS metric_time__year
              , subq_12.metric_time__extract_year AS metric_time__extract_year
              , subq_12.metric_time__extract_quarter AS metric_time__extract_quarter
              , subq_12.metric_time__extract_month AS metric_time__extract_month
              , subq_12.metric_time__extract_day AS metric_time__extract_day
              , subq_12.metric_time__extract_dow AS metric_time__extract_dow
              , subq_12.metric_time__extract_doy AS metric_time__extract_doy
              , subq_12.view AS view
              , subq_12.listing AS listing
              , subq_12.view__listing AS view__listing
              , subq_12.__views AS __views
            FROM (
              -- Metric Time Dimension 'viewed_at'
              SELECT
                subq_11.viewed_at__day
                , subq_11.viewed_at__week
                , subq_11.viewed_at__month
                , subq_11.viewed_at__quarter
                , subq_11.viewed_at__year
                , subq_11.viewed_at__extract_year
                , subq_11.viewed_at__extract_quarter
                , subq_11.viewed_at__extract_month
                , subq_11.viewed_at__extract_day
                , subq_11.viewed_at__extract_dow
                , subq_11.viewed_at__extract_doy
                , subq_11.view__viewed_at__day
                , subq_11.view__viewed_at__week
                , subq_11.view__viewed_at__month
                , subq_11.view__viewed_at__quarter
                , subq_11.view__viewed_at__year
                , subq_11.view__viewed_at__extract_year
                , subq_11.view__viewed_at__extract_quarter
                , subq_11.view__viewed_at__extract_month
                , subq_11.view__viewed_at__extract_day
                , subq_11.view__viewed_at__extract_dow
                , subq_11.view__viewed_at__extract_doy
                , subq_11.viewed_at__day AS metric_time__day
                , subq_11.viewed_at__week AS metric_time__week
                , subq_11.viewed_at__month AS metric_time__month
                , subq_11.viewed_at__quarter AS metric_time__quarter
                , subq_11.viewed_at__year AS metric_time__year
                , subq_11.viewed_at__extract_year AS metric_time__extract_year
                , subq_11.viewed_at__extract_quarter AS metric_time__extract_quarter
                , subq_11.viewed_at__extract_month AS metric_time__extract_month
                , subq_11.viewed_at__extract_day AS metric_time__extract_day
                , subq_11.viewed_at__extract_dow AS metric_time__extract_dow
                , subq_11.viewed_at__extract_doy AS metric_time__extract_doy
                , subq_11.view
                , subq_11.listing
                , subq_11.view__listing
                , subq_11.__views
              FROM (
                -- Read Elements From Semantic Model 'listing_views_source'
                SELECT
                  1 AS __views
                  , DATE_TRUNC('day', listing_views_source_src_36000.viewed_at) AS viewed_at__day
                  , DATE_TRUNC('week', listing_views_source_src_36000.viewed_at) AS viewed_at__week
                  , DATE_TRUNC('month', listing_views_source_src_36000.viewed_at) AS viewed_at__month
                  , DATE_TRUNC('quarter', listing_views_source_src_36000.viewed_at) AS viewed_at__quarter
                  , DATE_TRUNC('year', listing_views_source_src_36000.viewed_at) AS viewed_at__year
                  , EXTRACT(year FROM listing_views_source_src_36000.viewed_at) AS viewed_at__extract_year
                  , EXTRACT(quarter FROM listing_views_source_src_36000.viewed_at) AS viewed_at__extract_quarter
                  , EXTRACT(month FROM listing_views_source_src_36000.viewed_at) AS viewed_at__extract_month
                  , EXTRACT(day FROM listing_views_source_src_36000.viewed_at) AS viewed_at__extract_day
                  , EXTRACT(DAY_OF_WEEK FROM listing_views_source_src_36000.viewed_at) AS viewed_at__extract_dow
                  , EXTRACT(doy FROM listing_views_source_src_36000.viewed_at) AS viewed_at__extract_doy
                  , DATE_TRUNC('day', listing_views_source_src_36000.viewed_at) AS view__viewed_at__day
                  , DATE_TRUNC('week', listing_views_source_src_36000.viewed_at) AS view__viewed_at__week
                  , DATE_TRUNC('month', listing_views_source_src_36000.viewed_at) AS view__viewed_at__month
                  , DATE_TRUNC('quarter', listing_views_source_src_36000.viewed_at) AS view__viewed_at__quarter
                  , DATE_TRUNC('year', listing_views_source_src_36000.viewed_at) AS view__viewed_at__year
                  , EXTRACT(year FROM listing_views_source_src_36000.viewed_at) AS view__viewed_at__extract_year
                  , EXTRACT(quarter FROM listing_views_source_src_36000.viewed_at) AS view__viewed_at__extract_quarter
                  , EXTRACT(month FROM listing_views_source_src_36000.viewed_at) AS view__viewed_at__extract_month
                  , EXTRACT(day FROM listing_views_source_src_36000.viewed_at) AS view__viewed_at__extract_day
                  , EXTRACT(DAY_OF_WEEK FROM listing_views_source_src_36000.viewed_at) AS view__viewed_at__extract_dow
                  , EXTRACT(doy FROM listing_views_source_src_36000.viewed_at) AS view__viewed_at__extract_doy
                  , listing_views_source_src_36000.view_id AS view
                  , listing_views_source_src_36000.listing_id AS listing
                  , listing_views_source_src_36000.listing_id AS view__listing
                FROM ***************************.fct_role_listing_views listing_views_source_src_36000
              ) subq_11
            ) subq_12
            LEFT OUTER JOIN (
              -- Select: ['grade___cleanliness', 'listing']
              SELECT
                subq_13.listing
                , subq_13.grade___cleanliness
              FROM (
                -- Bind Role: cleanliness
                SELECT
                  subq_3.grade AS grade___cleanliness
                  , subq_3.grade AS subject__grade___cleanliness
                  , subq_3.grade AS listing__grade___cleanliness
                  , subq_3.score__grade AS score__grade___cleanliness
                  , subq_3.scored_at__day AS scored_at__day___cleanliness
                  , subq_3.scored_at__day AS subject__scored_at__day___cleanliness
                  , subq_3.scored_at__day AS listing__scored_at__day___cleanliness
                  , subq_3.scored_at__week AS scored_at__week___cleanliness
                  , subq_3.scored_at__week AS subject__scored_at__week___cleanliness
                  , subq_3.scored_at__week AS listing__scored_at__week___cleanliness
                  , subq_3.scored_at__month AS scored_at__month___cleanliness
                  , subq_3.scored_at__month AS subject__scored_at__month___cleanliness
                  , subq_3.scored_at__month AS listing__scored_at__month___cleanliness
                  , subq_3.scored_at__quarter AS scored_at__quarter___cleanliness
                  , subq_3.scored_at__quarter AS subject__scored_at__quarter___cleanliness
                  , subq_3.scored_at__quarter AS listing__scored_at__quarter___cleanliness
                  , subq_3.scored_at__year AS scored_at__year___cleanliness
                  , subq_3.scored_at__year AS subject__scored_at__year___cleanliness
                  , subq_3.scored_at__year AS listing__scored_at__year___cleanliness
                  , subq_3.scored_at__extract_year AS scored_at__extract_year___cleanliness
                  , subq_3.scored_at__extract_year AS subject__scored_at__extract_year___cleanliness
                  , subq_3.scored_at__extract_year AS listing__scored_at__extract_year___cleanliness
                  , subq_3.scored_at__extract_quarter AS scored_at__extract_quarter___cleanliness
                  , subq_3.scored_at__extract_quarter AS subject__scored_at__extract_quarter___cleanliness
                  , subq_3.scored_at__extract_quarter AS listing__scored_at__extract_quarter___cleanliness
                  , subq_3.scored_at__extract_month AS scored_at__extract_month___cleanliness
                  , subq_3.scored_at__extract_month AS subject__scored_at__extract_month___cleanliness
                  , subq_3.scored_at__extract_month AS listing__scored_at__extract_month___cleanliness
                  , subq_3.scored_at__extract_day AS scored_at__extract_day___cleanliness
                  , subq_3.scored_at__extract_day AS subject__scored_at__extract_day___cleanliness
                  , subq_3.scored_at__extract_day AS listing__scored_at__extract_day___cleanliness
                  , subq_3.scored_at__extract_dow AS scored_at__extract_dow___cleanliness
                  , subq_3.scored_at__extract_dow AS subject__scored_at__extract_dow___cleanliness
                  , subq_3.scored_at__extract_dow AS listing__scored_at__extract_dow___cleanliness
                  , subq_3.scored_at__extract_doy AS scored_at__extract_doy___cleanliness
                  , subq_3.scored_at__extract_doy AS subject__scored_at__extract_doy___cleanliness
                  , subq_3.scored_at__extract_doy AS listing__scored_at__extract_doy___cleanliness
                  , subq_3.score__scored_at__day AS score__scored_at__day___cleanliness
                  , subq_3.score__scored_at__week AS score__scored_at__week___cleanliness
                  , subq_3.score__scored_at__month AS score__scored_at__month___cleanliness
                  , subq_3.score__scored_at__quarter AS score__scored_at__quarter___cleanliness
                  , subq_3.score__scored_at__year AS score__scored_at__year___cleanliness
                  , subq_3.score__scored_at__extract_year AS score__scored_at__extract_year___cleanliness
                  , subq_3.score__scored_at__extract_quarter AS score__scored_at__extract_quarter___cleanliness
                  , subq_3.score__scored_at__extract_month AS score__scored_at__extract_month___cleanliness
                  , subq_3.score__scored_at__extract_day AS score__scored_at__extract_day___cleanliness
                  , subq_3.score__scored_at__extract_dow AS score__scored_at__extract_dow___cleanliness
                  , subq_3.score__scored_at__extract_doy AS score__scored_at__extract_doy___cleanliness
                  , subq_3.score
                  , subq_3.subject
                  , subq_3.listing
                  , subq_3.score__subject
                  , subq_3.score__listing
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
                ) subq_3
                WHERE subq_3.score_kind = 'cleanliness'
              ) subq_13
            ) subq_14
            ON
              subq_12.listing = subq_14.listing
          ) subq_15
        ) subq_16
      ) subq_17
      GROUP BY
        subq_17.listing__grade___cleanliness
    ) subq_18
  ) subq_19
  ON
    subq_10.listing__grade___cleanliness = subq_19.listing__grade___cleanliness
  GROUP BY
    COALESCE(subq_10.listing__grade___cleanliness, subq_19.listing__grade___cleanliness)
) subq_20
