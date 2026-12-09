test_name: test_multi_hop_with_role_on_last_hop
test_filename: test_role_rendering.py
sql_engine: ClickHouse
---
SELECT
  subq_16.guest__home_listing__grade___location
  , subq_16.bookings
FROM (
  SELECT
    subq_15.guest__home_listing__grade___location
    , subq_15.__bookings AS bookings
  FROM (
    SELECT
      subq_14.guest__home_listing__grade___location
      , SUM(subq_14.__bookings) AS __bookings
    FROM (
      SELECT
        subq_13.guest__home_listing__grade___location
        , subq_13.__bookings
      FROM (
        SELECT
          subq_12.guest__home_listing__grade___location
          , subq_12.__bookings
        FROM (
          SELECT
            subq_11.home_listing__grade___location AS guest__home_listing__grade___location
            , subq_5.ds__day AS ds__day
            , subq_5.ds__week AS ds__week
            , subq_5.ds__month AS ds__month
            , subq_5.ds__quarter AS ds__quarter
            , subq_5.ds__year AS ds__year
            , subq_5.ds__extract_year AS ds__extract_year
            , subq_5.ds__extract_quarter AS ds__extract_quarter
            , subq_5.ds__extract_month AS ds__extract_month
            , subq_5.ds__extract_day AS ds__extract_day
            , subq_5.ds__extract_dow AS ds__extract_dow
            , subq_5.ds__extract_doy AS ds__extract_doy
            , subq_5.booking__ds__day AS booking__ds__day
            , subq_5.booking__ds__week AS booking__ds__week
            , subq_5.booking__ds__month AS booking__ds__month
            , subq_5.booking__ds__quarter AS booking__ds__quarter
            , subq_5.booking__ds__year AS booking__ds__year
            , subq_5.booking__ds__extract_year AS booking__ds__extract_year
            , subq_5.booking__ds__extract_quarter AS booking__ds__extract_quarter
            , subq_5.booking__ds__extract_month AS booking__ds__extract_month
            , subq_5.booking__ds__extract_day AS booking__ds__extract_day
            , subq_5.booking__ds__extract_dow AS booking__ds__extract_dow
            , subq_5.booking__ds__extract_doy AS booking__ds__extract_doy
            , subq_5.metric_time__day AS metric_time__day
            , subq_5.metric_time__week AS metric_time__week
            , subq_5.metric_time__month AS metric_time__month
            , subq_5.metric_time__quarter AS metric_time__quarter
            , subq_5.metric_time__year AS metric_time__year
            , subq_5.metric_time__extract_year AS metric_time__extract_year
            , subq_5.metric_time__extract_quarter AS metric_time__extract_quarter
            , subq_5.metric_time__extract_month AS metric_time__extract_month
            , subq_5.metric_time__extract_day AS metric_time__extract_day
            , subq_5.metric_time__extract_dow AS metric_time__extract_dow
            , subq_5.metric_time__extract_doy AS metric_time__extract_doy
            , subq_5.booking AS booking
            , subq_5.guest AS guest
            , subq_5.host AS host
            , subq_5.listing AS listing
            , subq_5.booking__guest AS booking__guest
            , subq_5.booking__host AS booking__host
            , subq_5.booking__listing AS booking__listing
            , subq_5.__bookings_by_guests_in_ca AS __bookings_by_guests_in_ca
            , subq_5.__bookings_by_hosts_in_ca AS __bookings_by_hosts_in_ca
            , subq_5.__bookings AS __bookings
          FROM (
            SELECT
              subq_4.ds__day
              , subq_4.ds__week
              , subq_4.ds__month
              , subq_4.ds__quarter
              , subq_4.ds__year
              , subq_4.ds__extract_year
              , subq_4.ds__extract_quarter
              , subq_4.ds__extract_month
              , subq_4.ds__extract_day
              , subq_4.ds__extract_dow
              , subq_4.ds__extract_doy
              , subq_4.booking__ds__day
              , subq_4.booking__ds__week
              , subq_4.booking__ds__month
              , subq_4.booking__ds__quarter
              , subq_4.booking__ds__year
              , subq_4.booking__ds__extract_year
              , subq_4.booking__ds__extract_quarter
              , subq_4.booking__ds__extract_month
              , subq_4.booking__ds__extract_day
              , subq_4.booking__ds__extract_dow
              , subq_4.booking__ds__extract_doy
              , subq_4.ds__day AS metric_time__day
              , subq_4.ds__week AS metric_time__week
              , subq_4.ds__month AS metric_time__month
              , subq_4.ds__quarter AS metric_time__quarter
              , subq_4.ds__year AS metric_time__year
              , subq_4.ds__extract_year AS metric_time__extract_year
              , subq_4.ds__extract_quarter AS metric_time__extract_quarter
              , subq_4.ds__extract_month AS metric_time__extract_month
              , subq_4.ds__extract_day AS metric_time__extract_day
              , subq_4.ds__extract_dow AS metric_time__extract_dow
              , subq_4.ds__extract_doy AS metric_time__extract_doy
              , subq_4.booking
              , subq_4.guest
              , subq_4.host
              , subq_4.listing
              , subq_4.booking__guest
              , subq_4.booking__host
              , subq_4.booking__listing
              , subq_4.__bookings_by_guests_in_ca
              , subq_4.__bookings_by_hosts_in_ca
              , subq_4.__bookings
            FROM (
              SELECT
                1 AS __bookings_by_guests_in_ca
                , 1 AS __bookings_by_hosts_in_ca
                , 1 AS __bookings
                , toStartOfDay(bookings_source_src_36000.ds) AS ds__day
                , toStartOfWeek(bookings_source_src_36000.ds, 1) AS ds__week
                , toStartOfMonth(bookings_source_src_36000.ds) AS ds__month
                , toStartOfQuarter(bookings_source_src_36000.ds) AS ds__quarter
                , toStartOfYear(bookings_source_src_36000.ds) AS ds__year
                , toYear(bookings_source_src_36000.ds) AS ds__extract_year
                , toQuarter(bookings_source_src_36000.ds) AS ds__extract_quarter
                , toMonth(bookings_source_src_36000.ds) AS ds__extract_month
                , toDayOfMonth(bookings_source_src_36000.ds) AS ds__extract_day
                , toDayOfWeek(bookings_source_src_36000.ds, 0) AS ds__extract_dow
                , toDayOfYear(bookings_source_src_36000.ds) AS ds__extract_doy
                , toStartOfDay(bookings_source_src_36000.ds) AS booking__ds__day
                , toStartOfWeek(bookings_source_src_36000.ds, 1) AS booking__ds__week
                , toStartOfMonth(bookings_source_src_36000.ds) AS booking__ds__month
                , toStartOfQuarter(bookings_source_src_36000.ds) AS booking__ds__quarter
                , toStartOfYear(bookings_source_src_36000.ds) AS booking__ds__year
                , toYear(bookings_source_src_36000.ds) AS booking__ds__extract_year
                , toQuarter(bookings_source_src_36000.ds) AS booking__ds__extract_quarter
                , toMonth(bookings_source_src_36000.ds) AS booking__ds__extract_month
                , toDayOfMonth(bookings_source_src_36000.ds) AS booking__ds__extract_day
                , toDayOfWeek(bookings_source_src_36000.ds, 0) AS booking__ds__extract_dow
                , toDayOfYear(bookings_source_src_36000.ds) AS booking__ds__extract_doy
                , bookings_source_src_36000.booking_id AS booking
                , bookings_source_src_36000.guest_user_id AS guest
                , bookings_source_src_36000.host_user_id AS host
                , bookings_source_src_36000.listing_id AS listing
                , bookings_source_src_36000.guest_user_id AS booking__guest
                , bookings_source_src_36000.host_user_id AS booking__host
                , bookings_source_src_36000.listing_id AS booking__listing
              FROM ***************************.fct_role_bookings bookings_source_src_36000
            ) subq_4
          ) subq_5
          LEFT OUTER JOIN (
            SELECT
              subq_10.user
              , subq_10.home_listing__grade___location
            FROM (
              SELECT
                subq_9.grade___location AS home_listing__grade___location
                , subq_9.subject__grade___location AS home_listing__subject__grade___location
                , subq_9.score__grade___location AS home_listing__score__grade___location
                , subq_9.scored_at__day___location AS home_listing__scored_at__day___location
                , subq_9.subject__scored_at__day___location AS home_listing__subject__scored_at__day___location
                , subq_9.scored_at__week___location AS home_listing__scored_at__week___location
                , subq_9.subject__scored_at__week___location AS home_listing__subject__scored_at__week___location
                , subq_9.scored_at__month___location AS home_listing__scored_at__month___location
                , subq_9.subject__scored_at__month___location AS home_listing__subject__scored_at__month___location
                , subq_9.scored_at__quarter___location AS home_listing__scored_at__quarter___location
                , subq_9.subject__scored_at__quarter___location AS home_listing__subject__scored_at__quarter___location
                , subq_9.scored_at__year___location AS home_listing__scored_at__year___location
                , subq_9.subject__scored_at__year___location AS home_listing__subject__scored_at__year___location
                , subq_9.scored_at__extract_year___location AS home_listing__scored_at__extract_year___location
                , subq_9.subject__scored_at__extract_year___location AS home_listing__subject__scored_at__extract_year___location
                , subq_9.scored_at__extract_quarter___location AS home_listing__scored_at__extract_quarter___location
                , subq_9.subject__scored_at__extract_quarter___location AS home_listing__subject__scored_at__extract_quarter___location
                , subq_9.scored_at__extract_month___location AS home_listing__scored_at__extract_month___location
                , subq_9.subject__scored_at__extract_month___location AS home_listing__subject__scored_at__extract_month___location
                , subq_9.scored_at__extract_day___location AS home_listing__scored_at__extract_day___location
                , subq_9.subject__scored_at__extract_day___location AS home_listing__subject__scored_at__extract_day___location
                , subq_9.scored_at__extract_dow___location AS home_listing__scored_at__extract_dow___location
                , subq_9.subject__scored_at__extract_dow___location AS home_listing__subject__scored_at__extract_dow___location
                , subq_9.scored_at__extract_doy___location AS home_listing__scored_at__extract_doy___location
                , subq_9.subject__scored_at__extract_doy___location AS home_listing__subject__scored_at__extract_doy___location
                , subq_9.score__scored_at__day___location AS home_listing__score__scored_at__day___location
                , subq_9.score__scored_at__week___location AS home_listing__score__scored_at__week___location
                , subq_9.score__scored_at__month___location AS home_listing__score__scored_at__month___location
                , subq_9.score__scored_at__quarter___location AS home_listing__score__scored_at__quarter___location
                , subq_9.score__scored_at__year___location AS home_listing__score__scored_at__year___location
                , subq_9.score__scored_at__extract_year___location AS home_listing__score__scored_at__extract_year___location
                , subq_9.score__scored_at__extract_quarter___location AS home_listing__score__scored_at__extract_quarter___location
                , subq_9.score__scored_at__extract_month___location AS home_listing__score__scored_at__extract_month___location
                , subq_9.score__scored_at__extract_day___location AS home_listing__score__scored_at__extract_day___location
                , subq_9.score__scored_at__extract_dow___location AS home_listing__score__scored_at__extract_dow___location
                , subq_9.score__scored_at__extract_doy___location AS home_listing__score__scored_at__extract_doy___location
                , subq_9.score AS home_listing__score
                , subq_9.subject AS home_listing__subject
                , subq_9.score__subject AS home_listing__score__subject
                , subq_9.score__listing AS home_listing__score__listing
                , subq_6.user AS user
                , subq_6.home_listing AS home_listing
                , subq_6.user__home_listing AS user__home_listing
                , subq_6.home_state AS home_state
                , subq_6.user__home_state AS user__home_state
              FROM (
                SELECT
                  users_source_src_36000.home_state
                  , users_source_src_36000.home_state AS user__home_state
                  , users_source_src_36000.user_id AS user
                  , users_source_src_36000.home_listing_id AS home_listing
                  , users_source_src_36000.home_listing_id AS user__home_listing
                FROM ***************************.dim_role_users users_source_src_36000
              ) subq_6
              LEFT OUTER JOIN (
                SELECT
                  subq_8.scored_at__day___location
                  , subq_8.subject__scored_at__day___location
                  , subq_8.listing__scored_at__day___location
                  , subq_8.scored_at__week___location
                  , subq_8.subject__scored_at__week___location
                  , subq_8.listing__scored_at__week___location
                  , subq_8.scored_at__month___location
                  , subq_8.subject__scored_at__month___location
                  , subq_8.listing__scored_at__month___location
                  , subq_8.scored_at__quarter___location
                  , subq_8.subject__scored_at__quarter___location
                  , subq_8.listing__scored_at__quarter___location
                  , subq_8.scored_at__year___location
                  , subq_8.subject__scored_at__year___location
                  , subq_8.listing__scored_at__year___location
                  , subq_8.scored_at__extract_year___location
                  , subq_8.subject__scored_at__extract_year___location
                  , subq_8.listing__scored_at__extract_year___location
                  , subq_8.scored_at__extract_quarter___location
                  , subq_8.subject__scored_at__extract_quarter___location
                  , subq_8.listing__scored_at__extract_quarter___location
                  , subq_8.scored_at__extract_month___location
                  , subq_8.subject__scored_at__extract_month___location
                  , subq_8.listing__scored_at__extract_month___location
                  , subq_8.scored_at__extract_day___location
                  , subq_8.subject__scored_at__extract_day___location
                  , subq_8.listing__scored_at__extract_day___location
                  , subq_8.scored_at__extract_dow___location
                  , subq_8.subject__scored_at__extract_dow___location
                  , subq_8.listing__scored_at__extract_dow___location
                  , subq_8.scored_at__extract_doy___location
                  , subq_8.subject__scored_at__extract_doy___location
                  , subq_8.listing__scored_at__extract_doy___location
                  , subq_8.score__scored_at__day___location
                  , subq_8.score__scored_at__week___location
                  , subq_8.score__scored_at__month___location
                  , subq_8.score__scored_at__quarter___location
                  , subq_8.score__scored_at__year___location
                  , subq_8.score__scored_at__extract_year___location
                  , subq_8.score__scored_at__extract_quarter___location
                  , subq_8.score__scored_at__extract_month___location
                  , subq_8.score__scored_at__extract_day___location
                  , subq_8.score__scored_at__extract_dow___location
                  , subq_8.score__scored_at__extract_doy___location
                  , subq_8.score
                  , subq_8.subject
                  , subq_8.listing
                  , subq_8.score__subject
                  , subq_8.score__listing
                  , subq_8.grade___location
                  , subq_8.subject__grade___location
                  , subq_8.listing__grade___location
                  , subq_8.score__grade___location
                FROM (
                  SELECT
                    subq_7.grade AS grade___location
                    , subq_7.grade AS subject__grade___location
                    , subq_7.grade AS listing__grade___location
                    , subq_7.score__grade AS score__grade___location
                    , subq_7.scored_at__day AS scored_at__day___location
                    , subq_7.scored_at__day AS subject__scored_at__day___location
                    , subq_7.scored_at__day AS listing__scored_at__day___location
                    , subq_7.scored_at__week AS scored_at__week___location
                    , subq_7.scored_at__week AS subject__scored_at__week___location
                    , subq_7.scored_at__week AS listing__scored_at__week___location
                    , subq_7.scored_at__month AS scored_at__month___location
                    , subq_7.scored_at__month AS subject__scored_at__month___location
                    , subq_7.scored_at__month AS listing__scored_at__month___location
                    , subq_7.scored_at__quarter AS scored_at__quarter___location
                    , subq_7.scored_at__quarter AS subject__scored_at__quarter___location
                    , subq_7.scored_at__quarter AS listing__scored_at__quarter___location
                    , subq_7.scored_at__year AS scored_at__year___location
                    , subq_7.scored_at__year AS subject__scored_at__year___location
                    , subq_7.scored_at__year AS listing__scored_at__year___location
                    , subq_7.scored_at__extract_year AS scored_at__extract_year___location
                    , subq_7.scored_at__extract_year AS subject__scored_at__extract_year___location
                    , subq_7.scored_at__extract_year AS listing__scored_at__extract_year___location
                    , subq_7.scored_at__extract_quarter AS scored_at__extract_quarter___location
                    , subq_7.scored_at__extract_quarter AS subject__scored_at__extract_quarter___location
                    , subq_7.scored_at__extract_quarter AS listing__scored_at__extract_quarter___location
                    , subq_7.scored_at__extract_month AS scored_at__extract_month___location
                    , subq_7.scored_at__extract_month AS subject__scored_at__extract_month___location
                    , subq_7.scored_at__extract_month AS listing__scored_at__extract_month___location
                    , subq_7.scored_at__extract_day AS scored_at__extract_day___location
                    , subq_7.scored_at__extract_day AS subject__scored_at__extract_day___location
                    , subq_7.scored_at__extract_day AS listing__scored_at__extract_day___location
                    , subq_7.scored_at__extract_dow AS scored_at__extract_dow___location
                    , subq_7.scored_at__extract_dow AS subject__scored_at__extract_dow___location
                    , subq_7.scored_at__extract_dow AS listing__scored_at__extract_dow___location
                    , subq_7.scored_at__extract_doy AS scored_at__extract_doy___location
                    , subq_7.scored_at__extract_doy AS subject__scored_at__extract_doy___location
                    , subq_7.scored_at__extract_doy AS listing__scored_at__extract_doy___location
                    , subq_7.score__scored_at__day AS score__scored_at__day___location
                    , subq_7.score__scored_at__week AS score__scored_at__week___location
                    , subq_7.score__scored_at__month AS score__scored_at__month___location
                    , subq_7.score__scored_at__quarter AS score__scored_at__quarter___location
                    , subq_7.score__scored_at__year AS score__scored_at__year___location
                    , subq_7.score__scored_at__extract_year AS score__scored_at__extract_year___location
                    , subq_7.score__scored_at__extract_quarter AS score__scored_at__extract_quarter___location
                    , subq_7.score__scored_at__extract_month AS score__scored_at__extract_month___location
                    , subq_7.score__scored_at__extract_day AS score__scored_at__extract_day___location
                    , subq_7.score__scored_at__extract_dow AS score__scored_at__extract_dow___location
                    , subq_7.score__scored_at__extract_doy AS score__scored_at__extract_doy___location
                    , subq_7.score
                    , subq_7.subject
                    , subq_7.listing
                    , subq_7.score__subject
                    , subq_7.score__listing
                  FROM (
                    SELECT
                      listing_scores_source_src_36000.score_kind
                      , listing_scores_source_src_36000.grade
                      , toStartOfDay(listing_scores_source_src_36000.scored_at) AS scored_at__day
                      , toStartOfWeek(listing_scores_source_src_36000.scored_at, 1) AS scored_at__week
                      , toStartOfMonth(listing_scores_source_src_36000.scored_at) AS scored_at__month
                      , toStartOfQuarter(listing_scores_source_src_36000.scored_at) AS scored_at__quarter
                      , toStartOfYear(listing_scores_source_src_36000.scored_at) AS scored_at__year
                      , toYear(listing_scores_source_src_36000.scored_at) AS scored_at__extract_year
                      , toQuarter(listing_scores_source_src_36000.scored_at) AS scored_at__extract_quarter
                      , toMonth(listing_scores_source_src_36000.scored_at) AS scored_at__extract_month
                      , toDayOfMonth(listing_scores_source_src_36000.scored_at) AS scored_at__extract_day
                      , toDayOfWeek(listing_scores_source_src_36000.scored_at, 0) AS scored_at__extract_dow
                      , toDayOfYear(listing_scores_source_src_36000.scored_at) AS scored_at__extract_doy
                      , listing_scores_source_src_36000.score_kind AS score__score_kind
                      , listing_scores_source_src_36000.grade AS score__grade
                      , toStartOfDay(listing_scores_source_src_36000.scored_at) AS score__scored_at__day
                      , toStartOfWeek(listing_scores_source_src_36000.scored_at, 1) AS score__scored_at__week
                      , toStartOfMonth(listing_scores_source_src_36000.scored_at) AS score__scored_at__month
                      , toStartOfQuarter(listing_scores_source_src_36000.scored_at) AS score__scored_at__quarter
                      , toStartOfYear(listing_scores_source_src_36000.scored_at) AS score__scored_at__year
                      , toYear(listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_year
                      , toQuarter(listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_quarter
                      , toMonth(listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_month
                      , toDayOfMonth(listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_day
                      , toDayOfWeek(listing_scores_source_src_36000.scored_at, 0) AS score__scored_at__extract_dow
                      , toDayOfYear(listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_doy
                      , listing_scores_source_src_36000.score_id AS score
                      , listing_scores_source_src_36000.subject_user_id AS subject
                      , listing_scores_source_src_36000.listing_id AS listing
                      , listing_scores_source_src_36000.subject_user_id AS score__subject
                      , listing_scores_source_src_36000.listing_id AS score__listing
                    FROM ***************************.fct_role_listing_scores listing_scores_source_src_36000
                  ) subq_7
                  WHERE subq_7.score_kind = 'location'
                ) subq_8
              ) subq_9
              ON
                subq_6.home_listing = subq_9.listing
            ) subq_10
          ) subq_11
          ON
            subq_5.guest = subq_11.user
        ) subq_12
      ) subq_13
    ) subq_14
    GROUP BY
      subq_14.guest__home_listing__grade___location
  ) subq_15
) subq_16
SETTINGS join_use_nulls = 1
