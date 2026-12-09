test_name: test_entity_role_multi_hop_through_two_aliases
test_filename: test_entity_role_rendering.py
sql_engine: DuckDB
---
-- Write to DataTable
SELECT
  subq_19.guest__home_listing__country
  , subq_19.host__home_listing__country
  , subq_19.bookings
FROM (
  -- Compute Metrics via Expressions
  SELECT
    subq_18.guest__home_listing__country
    , subq_18.host__home_listing__country
    , subq_18.__bookings AS bookings
  FROM (
    -- Aggregate Inputs for Simple Metrics
    SELECT
      subq_17.guest__home_listing__country
      , subq_17.host__home_listing__country
      , SUM(subq_17.__bookings) AS __bookings
    FROM (
      -- Select: ['__bookings', 'guest__home_listing__country', 'host__home_listing__country']
      SELECT
        subq_16.guest__home_listing__country
        , subq_16.host__home_listing__country
        , subq_16.__bookings
      FROM (
        -- Select: ['__bookings', 'guest__home_listing__country', 'host__home_listing__country']
        SELECT
          subq_15.guest__home_listing__country
          , subq_15.host__home_listing__country
          , subq_15.__bookings
        FROM (
          -- Join Standard Outputs
          SELECT
            subq_12.home_listing__country AS guest__home_listing__country
            , subq_14.home_listing__country AS host__home_listing__country
            , subq_7.ds__day AS ds__day
            , subq_7.ds__week AS ds__week
            , subq_7.ds__month AS ds__month
            , subq_7.ds__quarter AS ds__quarter
            , subq_7.ds__year AS ds__year
            , subq_7.ds__extract_year AS ds__extract_year
            , subq_7.ds__extract_quarter AS ds__extract_quarter
            , subq_7.ds__extract_month AS ds__extract_month
            , subq_7.ds__extract_day AS ds__extract_day
            , subq_7.ds__extract_dow AS ds__extract_dow
            , subq_7.ds__extract_doy AS ds__extract_doy
            , subq_7.booking__ds__day AS booking__ds__day
            , subq_7.booking__ds__week AS booking__ds__week
            , subq_7.booking__ds__month AS booking__ds__month
            , subq_7.booking__ds__quarter AS booking__ds__quarter
            , subq_7.booking__ds__year AS booking__ds__year
            , subq_7.booking__ds__extract_year AS booking__ds__extract_year
            , subq_7.booking__ds__extract_quarter AS booking__ds__extract_quarter
            , subq_7.booking__ds__extract_month AS booking__ds__extract_month
            , subq_7.booking__ds__extract_day AS booking__ds__extract_day
            , subq_7.booking__ds__extract_dow AS booking__ds__extract_dow
            , subq_7.booking__ds__extract_doy AS booking__ds__extract_doy
            , subq_7.metric_time__day AS metric_time__day
            , subq_7.metric_time__week AS metric_time__week
            , subq_7.metric_time__month AS metric_time__month
            , subq_7.metric_time__quarter AS metric_time__quarter
            , subq_7.metric_time__year AS metric_time__year
            , subq_7.metric_time__extract_year AS metric_time__extract_year
            , subq_7.metric_time__extract_quarter AS metric_time__extract_quarter
            , subq_7.metric_time__extract_month AS metric_time__extract_month
            , subq_7.metric_time__extract_day AS metric_time__extract_day
            , subq_7.metric_time__extract_dow AS metric_time__extract_dow
            , subq_7.metric_time__extract_doy AS metric_time__extract_doy
            , subq_7.booking AS booking
            , subq_7.guest AS guest
            , subq_7.host AS host
            , subq_7.listing AS listing
            , subq_7.booking__guest AS booking__guest
            , subq_7.booking__host AS booking__host
            , subq_7.booking__listing AS booking__listing
            , subq_7.__bookings_by_guests_in_ca AS __bookings_by_guests_in_ca
            , subq_7.__bookings_by_hosts_in_ca AS __bookings_by_hosts_in_ca
            , subq_7.__bookings AS __bookings
          FROM (
            -- Metric Time Dimension 'ds'
            SELECT
              subq_6.ds__day
              , subq_6.ds__week
              , subq_6.ds__month
              , subq_6.ds__quarter
              , subq_6.ds__year
              , subq_6.ds__extract_year
              , subq_6.ds__extract_quarter
              , subq_6.ds__extract_month
              , subq_6.ds__extract_day
              , subq_6.ds__extract_dow
              , subq_6.ds__extract_doy
              , subq_6.booking__ds__day
              , subq_6.booking__ds__week
              , subq_6.booking__ds__month
              , subq_6.booking__ds__quarter
              , subq_6.booking__ds__year
              , subq_6.booking__ds__extract_year
              , subq_6.booking__ds__extract_quarter
              , subq_6.booking__ds__extract_month
              , subq_6.booking__ds__extract_day
              , subq_6.booking__ds__extract_dow
              , subq_6.booking__ds__extract_doy
              , subq_6.ds__day AS metric_time__day
              , subq_6.ds__week AS metric_time__week
              , subq_6.ds__month AS metric_time__month
              , subq_6.ds__quarter AS metric_time__quarter
              , subq_6.ds__year AS metric_time__year
              , subq_6.ds__extract_year AS metric_time__extract_year
              , subq_6.ds__extract_quarter AS metric_time__extract_quarter
              , subq_6.ds__extract_month AS metric_time__extract_month
              , subq_6.ds__extract_day AS metric_time__extract_day
              , subq_6.ds__extract_dow AS metric_time__extract_dow
              , subq_6.ds__extract_doy AS metric_time__extract_doy
              , subq_6.booking
              , subq_6.guest
              , subq_6.host
              , subq_6.listing
              , subq_6.booking__guest
              , subq_6.booking__host
              , subq_6.booking__listing
              , subq_6.__bookings_by_guests_in_ca
              , subq_6.__bookings_by_hosts_in_ca
              , subq_6.__bookings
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
            ) subq_6
          ) subq_7
          LEFT OUTER JOIN (
            -- Select: ['home_listing__country', 'user']
            SELECT
              subq_11.user
              , subq_11.home_listing__country
            FROM (
              -- Join Standard Outputs
              SELECT
                subq_10.country AS home_listing__country
                , subq_8.user AS user
                , subq_8.home_listing AS home_listing
                , subq_8.user__home_listing AS user__home_listing
                , subq_8.home_state AS home_state
                , subq_8.user__home_state AS user__home_state
              FROM (
                -- Read Elements From Semantic Model 'users_source'
                SELECT
                  users_source_src_36000.home_state
                  , users_source_src_36000.home_state AS user__home_state
                  , users_source_src_36000.user_id AS user
                  , users_source_src_36000.home_listing_id AS home_listing
                  , users_source_src_36000.home_listing_id AS user__home_listing
                FROM ***************************.dim_role_users users_source_src_36000
              ) subq_8
              LEFT OUTER JOIN (
                -- Select: ['country', 'listing__country', 'listing']
                SELECT
                  subq_9.listing
                  , subq_9.country
                  , subq_9.listing__country
                FROM (
                  -- Read Elements From Semantic Model 'listings_source'
                  SELECT
                    listings_source_src_36000.country
                    , listings_source_src_36000.country AS listing__country
                    , listings_source_src_36000.listing_id AS listing
                  FROM ***************************.dim_role_listings listings_source_src_36000
                ) subq_9
              ) subq_10
              ON
                subq_8.home_listing = subq_10.listing
            ) subq_11
          ) subq_12
          ON
            subq_7.guest = subq_12.user
          LEFT OUTER JOIN (
            -- Select: ['home_listing__country', 'user']
            SELECT
              subq_13.user
              , subq_13.home_listing__country
            FROM (
              -- Join Standard Outputs
              SELECT
                subq_10.country AS home_listing__country
                , subq_8.user AS user
                , subq_8.home_listing AS home_listing
                , subq_8.user__home_listing AS user__home_listing
                , subq_8.home_state AS home_state
                , subq_8.user__home_state AS user__home_state
              FROM (
                -- Read Elements From Semantic Model 'users_source'
                SELECT
                  users_source_src_36000.home_state
                  , users_source_src_36000.home_state AS user__home_state
                  , users_source_src_36000.user_id AS user
                  , users_source_src_36000.home_listing_id AS home_listing
                  , users_source_src_36000.home_listing_id AS user__home_listing
                FROM ***************************.dim_role_users users_source_src_36000
              ) subq_8
              LEFT OUTER JOIN (
                -- Select: ['country', 'listing__country', 'listing']
                SELECT
                  subq_9.listing
                  , subq_9.country
                  , subq_9.listing__country
                FROM (
                  -- Read Elements From Semantic Model 'listings_source'
                  SELECT
                    listings_source_src_36000.country
                    , listings_source_src_36000.country AS listing__country
                    , listings_source_src_36000.listing_id AS listing
                  FROM ***************************.dim_role_listings listings_source_src_36000
                ) subq_9
              ) subq_10
              ON
                subq_8.home_listing = subq_10.listing
            ) subq_13
          ) subq_14
          ON
            subq_7.host = subq_14.user
        ) subq_15
      ) subq_16
    ) subq_17
    GROUP BY
      subq_17.guest__home_listing__country
      , subq_17.host__home_listing__country
  ) subq_18
) subq_19
