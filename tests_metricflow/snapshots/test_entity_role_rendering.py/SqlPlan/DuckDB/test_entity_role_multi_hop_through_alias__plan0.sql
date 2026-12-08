test_name: test_entity_role_multi_hop_through_alias
test_filename: test_entity_role_rendering.py
sql_engine: DuckDB
---
-- Write to DataTable
SELECT
  subq_14.guest__home_listing__country
  , subq_14.bookings
FROM (
  -- Compute Metrics via Expressions
  SELECT
    subq_13.guest__home_listing__country
    , subq_13.__bookings AS bookings
  FROM (
    -- Aggregate Inputs for Simple Metrics
    SELECT
      subq_12.guest__home_listing__country
      , SUM(subq_12.__bookings) AS __bookings
    FROM (
      -- Select: ['__bookings', 'guest__home_listing__country']
      SELECT
        subq_11.guest__home_listing__country
        , subq_11.__bookings
      FROM (
        -- Select: ['__bookings', 'guest__home_listing__country']
        SELECT
          subq_10.guest__home_listing__country
          , subq_10.__bookings
        FROM (
          -- Join Standard Outputs
          SELECT
            subq_9.home_listing__country AS guest__home_listing__country
            , subq_4.ds__day AS ds__day
            , subq_4.ds__week AS ds__week
            , subq_4.ds__month AS ds__month
            , subq_4.ds__quarter AS ds__quarter
            , subq_4.ds__year AS ds__year
            , subq_4.ds__extract_year AS ds__extract_year
            , subq_4.ds__extract_quarter AS ds__extract_quarter
            , subq_4.ds__extract_month AS ds__extract_month
            , subq_4.ds__extract_day AS ds__extract_day
            , subq_4.ds__extract_dow AS ds__extract_dow
            , subq_4.ds__extract_doy AS ds__extract_doy
            , subq_4.booking__ds__day AS booking__ds__day
            , subq_4.booking__ds__week AS booking__ds__week
            , subq_4.booking__ds__month AS booking__ds__month
            , subq_4.booking__ds__quarter AS booking__ds__quarter
            , subq_4.booking__ds__year AS booking__ds__year
            , subq_4.booking__ds__extract_year AS booking__ds__extract_year
            , subq_4.booking__ds__extract_quarter AS booking__ds__extract_quarter
            , subq_4.booking__ds__extract_month AS booking__ds__extract_month
            , subq_4.booking__ds__extract_day AS booking__ds__extract_day
            , subq_4.booking__ds__extract_dow AS booking__ds__extract_dow
            , subq_4.booking__ds__extract_doy AS booking__ds__extract_doy
            , subq_4.metric_time__day AS metric_time__day
            , subq_4.metric_time__week AS metric_time__week
            , subq_4.metric_time__month AS metric_time__month
            , subq_4.metric_time__quarter AS metric_time__quarter
            , subq_4.metric_time__year AS metric_time__year
            , subq_4.metric_time__extract_year AS metric_time__extract_year
            , subq_4.metric_time__extract_quarter AS metric_time__extract_quarter
            , subq_4.metric_time__extract_month AS metric_time__extract_month
            , subq_4.metric_time__extract_day AS metric_time__extract_day
            , subq_4.metric_time__extract_dow AS metric_time__extract_dow
            , subq_4.metric_time__extract_doy AS metric_time__extract_doy
            , subq_4.booking AS booking
            , subq_4.guest AS guest
            , subq_4.host AS host
            , subq_4.listing AS listing
            , subq_4.booking__guest AS booking__guest
            , subq_4.booking__host AS booking__host
            , subq_4.booking__listing AS booking__listing
            , subq_4.__bookings_by_guests_in_ca AS __bookings_by_guests_in_ca
            , subq_4.__bookings_by_hosts_in_ca AS __bookings_by_hosts_in_ca
            , subq_4.__bookings AS __bookings
          FROM (
            -- Metric Time Dimension 'ds'
            SELECT
              subq_3.ds__day
              , subq_3.ds__week
              , subq_3.ds__month
              , subq_3.ds__quarter
              , subq_3.ds__year
              , subq_3.ds__extract_year
              , subq_3.ds__extract_quarter
              , subq_3.ds__extract_month
              , subq_3.ds__extract_day
              , subq_3.ds__extract_dow
              , subq_3.ds__extract_doy
              , subq_3.booking__ds__day
              , subq_3.booking__ds__week
              , subq_3.booking__ds__month
              , subq_3.booking__ds__quarter
              , subq_3.booking__ds__year
              , subq_3.booking__ds__extract_year
              , subq_3.booking__ds__extract_quarter
              , subq_3.booking__ds__extract_month
              , subq_3.booking__ds__extract_day
              , subq_3.booking__ds__extract_dow
              , subq_3.booking__ds__extract_doy
              , subq_3.ds__day AS metric_time__day
              , subq_3.ds__week AS metric_time__week
              , subq_3.ds__month AS metric_time__month
              , subq_3.ds__quarter AS metric_time__quarter
              , subq_3.ds__year AS metric_time__year
              , subq_3.ds__extract_year AS metric_time__extract_year
              , subq_3.ds__extract_quarter AS metric_time__extract_quarter
              , subq_3.ds__extract_month AS metric_time__extract_month
              , subq_3.ds__extract_day AS metric_time__extract_day
              , subq_3.ds__extract_dow AS metric_time__extract_dow
              , subq_3.ds__extract_doy AS metric_time__extract_doy
              , subq_3.booking
              , subq_3.guest
              , subq_3.host
              , subq_3.listing
              , subq_3.booking__guest
              , subq_3.booking__host
              , subq_3.booking__listing
              , subq_3.__bookings_by_guests_in_ca
              , subq_3.__bookings_by_hosts_in_ca
              , subq_3.__bookings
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
            ) subq_3
          ) subq_4
          LEFT OUTER JOIN (
            -- Select: ['home_listing__country', 'user']
            SELECT
              subq_8.user
              , subq_8.home_listing__country
            FROM (
              -- Join Standard Outputs
              SELECT
                subq_7.country AS home_listing__country
                , subq_5.user AS user
                , subq_5.home_listing AS home_listing
                , subq_5.user__home_listing AS user__home_listing
                , subq_5.home_state AS home_state
                , subq_5.user__home_state AS user__home_state
              FROM (
                -- Read Elements From Semantic Model 'users_source'
                SELECT
                  users_source_src_36000.home_state
                  , users_source_src_36000.home_state AS user__home_state
                  , users_source_src_36000.user_id AS user
                  , users_source_src_36000.home_listing_id AS home_listing
                  , users_source_src_36000.home_listing_id AS user__home_listing
                FROM ***************************.dim_role_users users_source_src_36000
              ) subq_5
              LEFT OUTER JOIN (
                -- Select: ['country', 'listing__country', 'listing']
                SELECT
                  subq_6.listing
                  , subq_6.country
                  , subq_6.listing__country
                FROM (
                  -- Read Elements From Semantic Model 'listings_source'
                  SELECT
                    listings_source_src_36000.country
                    , listings_source_src_36000.country AS listing__country
                    , listings_source_src_36000.listing_id AS listing
                  FROM ***************************.dim_role_listings listings_source_src_36000
                ) subq_6
              ) subq_7
              ON
                subq_5.home_listing = subq_7.listing
            ) subq_8
          ) subq_9
          ON
            subq_4.guest = subq_9.user
        ) subq_10
      ) subq_11
    ) subq_12
    GROUP BY
      subq_12.guest__home_listing__country
  ) subq_13
) subq_14
