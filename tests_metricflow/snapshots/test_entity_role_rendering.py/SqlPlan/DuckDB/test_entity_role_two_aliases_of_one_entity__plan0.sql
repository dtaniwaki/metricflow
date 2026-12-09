test_name: test_entity_role_two_aliases_of_one_entity
test_filename: test_entity_role_rendering.py
sql_engine: DuckDB
---
-- Write to DataTable
SELECT
  subq_10.guest__home_state
  , subq_10.host__home_state
  , subq_10.bookings
FROM (
  -- Compute Metrics via Expressions
  SELECT
    subq_9.guest__home_state
    , subq_9.host__home_state
    , subq_9.__bookings AS bookings
  FROM (
    -- Aggregate Inputs for Simple Metrics
    SELECT
      subq_8.guest__home_state
      , subq_8.host__home_state
      , SUM(subq_8.__bookings) AS __bookings
    FROM (
      -- Select: ['__bookings', 'guest__home_state', 'host__home_state']
      SELECT
        subq_7.guest__home_state
        , subq_7.host__home_state
        , subq_7.__bookings
      FROM (
        -- Select: ['__bookings', 'guest__home_state', 'host__home_state']
        SELECT
          subq_6.guest__home_state
          , subq_6.host__home_state
          , subq_6.__bookings
        FROM (
          -- Join Standard Outputs
          SELECT
            subq_3.home_state AS guest__home_state
            , subq_5.home_state AS host__home_state
            , subq_1.ds__day AS ds__day
            , subq_1.ds__week AS ds__week
            , subq_1.ds__month AS ds__month
            , subq_1.ds__quarter AS ds__quarter
            , subq_1.ds__year AS ds__year
            , subq_1.ds__extract_year AS ds__extract_year
            , subq_1.ds__extract_quarter AS ds__extract_quarter
            , subq_1.ds__extract_month AS ds__extract_month
            , subq_1.ds__extract_day AS ds__extract_day
            , subq_1.ds__extract_dow AS ds__extract_dow
            , subq_1.ds__extract_doy AS ds__extract_doy
            , subq_1.booking__ds__day AS booking__ds__day
            , subq_1.booking__ds__week AS booking__ds__week
            , subq_1.booking__ds__month AS booking__ds__month
            , subq_1.booking__ds__quarter AS booking__ds__quarter
            , subq_1.booking__ds__year AS booking__ds__year
            , subq_1.booking__ds__extract_year AS booking__ds__extract_year
            , subq_1.booking__ds__extract_quarter AS booking__ds__extract_quarter
            , subq_1.booking__ds__extract_month AS booking__ds__extract_month
            , subq_1.booking__ds__extract_day AS booking__ds__extract_day
            , subq_1.booking__ds__extract_dow AS booking__ds__extract_dow
            , subq_1.booking__ds__extract_doy AS booking__ds__extract_doy
            , subq_1.metric_time__day AS metric_time__day
            , subq_1.metric_time__week AS metric_time__week
            , subq_1.metric_time__month AS metric_time__month
            , subq_1.metric_time__quarter AS metric_time__quarter
            , subq_1.metric_time__year AS metric_time__year
            , subq_1.metric_time__extract_year AS metric_time__extract_year
            , subq_1.metric_time__extract_quarter AS metric_time__extract_quarter
            , subq_1.metric_time__extract_month AS metric_time__extract_month
            , subq_1.metric_time__extract_day AS metric_time__extract_day
            , subq_1.metric_time__extract_dow AS metric_time__extract_dow
            , subq_1.metric_time__extract_doy AS metric_time__extract_doy
            , subq_1.booking AS booking
            , subq_1.guest AS guest
            , subq_1.host AS host
            , subq_1.listing AS listing
            , subq_1.booking__guest AS booking__guest
            , subq_1.booking__host AS booking__host
            , subq_1.booking__listing AS booking__listing
            , subq_1.__bookings_by_guests_in_ca AS __bookings_by_guests_in_ca
            , subq_1.__bookings_by_hosts_in_ca AS __bookings_by_hosts_in_ca
            , subq_1.__bookings AS __bookings
          FROM (
            -- Metric Time Dimension 'ds'
            SELECT
              subq_0.ds__day
              , subq_0.ds__week
              , subq_0.ds__month
              , subq_0.ds__quarter
              , subq_0.ds__year
              , subq_0.ds__extract_year
              , subq_0.ds__extract_quarter
              , subq_0.ds__extract_month
              , subq_0.ds__extract_day
              , subq_0.ds__extract_dow
              , subq_0.ds__extract_doy
              , subq_0.booking__ds__day
              , subq_0.booking__ds__week
              , subq_0.booking__ds__month
              , subq_0.booking__ds__quarter
              , subq_0.booking__ds__year
              , subq_0.booking__ds__extract_year
              , subq_0.booking__ds__extract_quarter
              , subq_0.booking__ds__extract_month
              , subq_0.booking__ds__extract_day
              , subq_0.booking__ds__extract_dow
              , subq_0.booking__ds__extract_doy
              , subq_0.ds__day AS metric_time__day
              , subq_0.ds__week AS metric_time__week
              , subq_0.ds__month AS metric_time__month
              , subq_0.ds__quarter AS metric_time__quarter
              , subq_0.ds__year AS metric_time__year
              , subq_0.ds__extract_year AS metric_time__extract_year
              , subq_0.ds__extract_quarter AS metric_time__extract_quarter
              , subq_0.ds__extract_month AS metric_time__extract_month
              , subq_0.ds__extract_day AS metric_time__extract_day
              , subq_0.ds__extract_dow AS metric_time__extract_dow
              , subq_0.ds__extract_doy AS metric_time__extract_doy
              , subq_0.booking
              , subq_0.guest
              , subq_0.host
              , subq_0.listing
              , subq_0.booking__guest
              , subq_0.booking__host
              , subq_0.booking__listing
              , subq_0.__bookings_by_guests_in_ca
              , subq_0.__bookings_by_hosts_in_ca
              , subq_0.__bookings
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
                , EXTRACT(isodow FROM bookings_source_src_36000.ds) AS ds__extract_dow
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
                , EXTRACT(isodow FROM bookings_source_src_36000.ds) AS booking__ds__extract_dow
                , EXTRACT(doy FROM bookings_source_src_36000.ds) AS booking__ds__extract_doy
                , bookings_source_src_36000.booking_id AS booking
                , bookings_source_src_36000.guest_user_id AS guest
                , bookings_source_src_36000.host_user_id AS host
                , bookings_source_src_36000.listing_id AS listing
                , bookings_source_src_36000.guest_user_id AS booking__guest
                , bookings_source_src_36000.host_user_id AS booking__host
                , bookings_source_src_36000.listing_id AS booking__listing
              FROM ***************************.fct_role_bookings bookings_source_src_36000
            ) subq_0
          ) subq_1
          LEFT OUTER JOIN (
            -- Select: ['home_state', 'user']
            SELECT
              subq_2.user
              , subq_2.home_state
            FROM (
              -- Read Elements From Semantic Model 'users_source'
              SELECT
                users_source_src_36000.home_state
                , users_source_src_36000.home_state AS user__home_state
                , users_source_src_36000.user_id AS user
                , users_source_src_36000.home_listing_id AS home_listing
                , users_source_src_36000.home_listing_id AS user__home_listing
              FROM ***************************.dim_role_users users_source_src_36000
            ) subq_2
          ) subq_3
          ON
            subq_1.guest = subq_3.user
          LEFT OUTER JOIN (
            -- Select: ['home_state', 'user']
            SELECT
              subq_4.user
              , subq_4.home_state
            FROM (
              -- Read Elements From Semantic Model 'users_source'
              SELECT
                users_source_src_36000.home_state
                , users_source_src_36000.home_state AS user__home_state
                , users_source_src_36000.user_id AS user
                , users_source_src_36000.home_listing_id AS home_listing
                , users_source_src_36000.home_listing_id AS user__home_listing
              FROM ***************************.dim_role_users users_source_src_36000
            ) subq_4
          ) subq_5
          ON
            subq_1.host = subq_5.user
        ) subq_6
      ) subq_7
    ) subq_8
    GROUP BY
      subq_8.guest__home_state
      , subq_8.host__home_state
  ) subq_9
) subq_10
