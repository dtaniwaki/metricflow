test_name: test_dimension_only_query_with_only_roles
test_filename: test_role_rendering.py
sql_engine: DuckDB
---
-- Write to DataTable
SELECT
  subq_11.listing__grade__cleanliness
  , subq_11.listing__grade__location
FROM (
  -- Select: ['listing__grade__cleanliness', 'listing__grade__location']
  SELECT
    subq_10.listing__grade__cleanliness
    , subq_10.listing__grade__location
  FROM (
    -- Select: ['listing__grade__cleanliness', 'listing__grade__location']
    SELECT
      subq_9.listing__grade__cleanliness
      , subq_9.listing__grade__location
    FROM (
      -- Join Standard Outputs
      SELECT
        subq_5.grade__cleanliness AS listing__grade__cleanliness
        , subq_8.grade__location AS listing__grade__location
        , subq_3.scored_at__day__cleanliness AS scored_at__day__cleanliness
        , subq_3.scored_at__week__cleanliness AS scored_at__week__cleanliness
        , subq_3.scored_at__month__cleanliness AS scored_at__month__cleanliness
        , subq_3.scored_at__quarter__cleanliness AS scored_at__quarter__cleanliness
        , subq_3.scored_at__year__cleanliness AS scored_at__year__cleanliness
        , subq_3.scored_at__extract_year__cleanliness AS scored_at__extract_year__cleanliness
        , subq_3.scored_at__extract_quarter__cleanliness AS scored_at__extract_quarter__cleanliness
        , subq_3.scored_at__extract_month__cleanliness AS scored_at__extract_month__cleanliness
        , subq_3.scored_at__extract_day__cleanliness AS scored_at__extract_day__cleanliness
        , subq_3.scored_at__extract_dow__cleanliness AS scored_at__extract_dow__cleanliness
        , subq_3.scored_at__extract_doy__cleanliness AS scored_at__extract_doy__cleanliness
        , subq_3.score__scored_at__day__cleanliness AS score__scored_at__day__cleanliness
        , subq_3.score__scored_at__week__cleanliness AS score__scored_at__week__cleanliness
        , subq_3.score__scored_at__month__cleanliness AS score__scored_at__month__cleanliness
        , subq_3.score__scored_at__quarter__cleanliness AS score__scored_at__quarter__cleanliness
        , subq_3.score__scored_at__year__cleanliness AS score__scored_at__year__cleanliness
        , subq_3.score__scored_at__extract_year__cleanliness AS score__scored_at__extract_year__cleanliness
        , subq_3.score__scored_at__extract_quarter__cleanliness AS score__scored_at__extract_quarter__cleanliness
        , subq_3.score__scored_at__extract_month__cleanliness AS score__scored_at__extract_month__cleanliness
        , subq_3.score__scored_at__extract_day__cleanliness AS score__scored_at__extract_day__cleanliness
        , subq_3.score__scored_at__extract_dow__cleanliness AS score__scored_at__extract_dow__cleanliness
        , subq_3.score__scored_at__extract_doy__cleanliness AS score__scored_at__extract_doy__cleanliness
        , subq_3.score AS score
        , subq_3.subject AS subject
        , subq_3.listing AS listing
        , subq_3.score__subject AS score__subject
        , subq_3.score__listing AS score__listing
        , subq_3.score_kind__cleanliness AS score_kind__cleanliness
        , subq_3.grade__cleanliness AS grade__cleanliness
        , subq_3.score__score_kind__cleanliness AS score__score_kind__cleanliness
        , subq_3.score__grade__cleanliness AS score__grade__cleanliness
      FROM (
        -- Bind Role: cleanliness
        SELECT
          subq_2.score_kind AS score_kind__cleanliness
          , subq_2.grade AS grade__cleanliness
          , subq_2.score__score_kind AS score__score_kind__cleanliness
          , subq_2.score__grade AS score__grade__cleanliness
          , subq_2.scored_at__day AS scored_at__day__cleanliness
          , subq_2.scored_at__week AS scored_at__week__cleanliness
          , subq_2.scored_at__month AS scored_at__month__cleanliness
          , subq_2.scored_at__quarter AS scored_at__quarter__cleanliness
          , subq_2.scored_at__year AS scored_at__year__cleanliness
          , subq_2.scored_at__extract_year AS scored_at__extract_year__cleanliness
          , subq_2.scored_at__extract_quarter AS scored_at__extract_quarter__cleanliness
          , subq_2.scored_at__extract_month AS scored_at__extract_month__cleanliness
          , subq_2.scored_at__extract_day AS scored_at__extract_day__cleanliness
          , subq_2.scored_at__extract_dow AS scored_at__extract_dow__cleanliness
          , subq_2.scored_at__extract_doy AS scored_at__extract_doy__cleanliness
          , subq_2.score__scored_at__day AS score__scored_at__day__cleanliness
          , subq_2.score__scored_at__week AS score__scored_at__week__cleanliness
          , subq_2.score__scored_at__month AS score__scored_at__month__cleanliness
          , subq_2.score__scored_at__quarter AS score__scored_at__quarter__cleanliness
          , subq_2.score__scored_at__year AS score__scored_at__year__cleanliness
          , subq_2.score__scored_at__extract_year AS score__scored_at__extract_year__cleanliness
          , subq_2.score__scored_at__extract_quarter AS score__scored_at__extract_quarter__cleanliness
          , subq_2.score__scored_at__extract_month AS score__scored_at__extract_month__cleanliness
          , subq_2.score__scored_at__extract_day AS score__scored_at__extract_day__cleanliness
          , subq_2.score__scored_at__extract_dow AS score__scored_at__extract_dow__cleanliness
          , subq_2.score__scored_at__extract_doy AS score__scored_at__extract_doy__cleanliness
          , subq_2.score
          , subq_2.subject
          , subq_2.listing
          , subq_2.score__subject
          , subq_2.score__listing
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
            , EXTRACT(isodow FROM listing_scores_source_src_36000.scored_at) AS scored_at__extract_dow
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
            , EXTRACT(isodow FROM listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_dow
            , EXTRACT(doy FROM listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_doy
            , listing_scores_source_src_36000.score_id AS score
            , listing_scores_source_src_36000.subject_user_id AS subject
            , listing_scores_source_src_36000.listing_id AS listing
            , listing_scores_source_src_36000.subject_user_id AS score__subject
            , listing_scores_source_src_36000.listing_id AS score__listing
          FROM ***************************.fct_role_listing_scores listing_scores_source_src_36000
        ) subq_2
        WHERE subq_2.score_kind = 'cleanliness'
      ) subq_3
      LEFT OUTER JOIN (
        -- Select: ['grade__cleanliness', 'listing']
        SELECT
          subq_4.listing
          , subq_4.grade__cleanliness
        FROM (
          -- Bind Role: cleanliness
          SELECT
            subq_2.score_kind AS score_kind__cleanliness
            , subq_2.grade AS grade__cleanliness
            , subq_2.score__score_kind AS score__score_kind__cleanliness
            , subq_2.score__grade AS score__grade__cleanliness
            , subq_2.scored_at__day AS scored_at__day__cleanliness
            , subq_2.scored_at__week AS scored_at__week__cleanliness
            , subq_2.scored_at__month AS scored_at__month__cleanliness
            , subq_2.scored_at__quarter AS scored_at__quarter__cleanliness
            , subq_2.scored_at__year AS scored_at__year__cleanliness
            , subq_2.scored_at__extract_year AS scored_at__extract_year__cleanliness
            , subq_2.scored_at__extract_quarter AS scored_at__extract_quarter__cleanliness
            , subq_2.scored_at__extract_month AS scored_at__extract_month__cleanliness
            , subq_2.scored_at__extract_day AS scored_at__extract_day__cleanliness
            , subq_2.scored_at__extract_dow AS scored_at__extract_dow__cleanliness
            , subq_2.scored_at__extract_doy AS scored_at__extract_doy__cleanliness
            , subq_2.score__scored_at__day AS score__scored_at__day__cleanliness
            , subq_2.score__scored_at__week AS score__scored_at__week__cleanliness
            , subq_2.score__scored_at__month AS score__scored_at__month__cleanliness
            , subq_2.score__scored_at__quarter AS score__scored_at__quarter__cleanliness
            , subq_2.score__scored_at__year AS score__scored_at__year__cleanliness
            , subq_2.score__scored_at__extract_year AS score__scored_at__extract_year__cleanliness
            , subq_2.score__scored_at__extract_quarter AS score__scored_at__extract_quarter__cleanliness
            , subq_2.score__scored_at__extract_month AS score__scored_at__extract_month__cleanliness
            , subq_2.score__scored_at__extract_day AS score__scored_at__extract_day__cleanliness
            , subq_2.score__scored_at__extract_dow AS score__scored_at__extract_dow__cleanliness
            , subq_2.score__scored_at__extract_doy AS score__scored_at__extract_doy__cleanliness
            , subq_2.score
            , subq_2.subject
            , subq_2.listing
            , subq_2.score__subject
            , subq_2.score__listing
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
              , EXTRACT(isodow FROM listing_scores_source_src_36000.scored_at) AS scored_at__extract_dow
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
              , EXTRACT(isodow FROM listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_dow
              , EXTRACT(doy FROM listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_doy
              , listing_scores_source_src_36000.score_id AS score
              , listing_scores_source_src_36000.subject_user_id AS subject
              , listing_scores_source_src_36000.listing_id AS listing
              , listing_scores_source_src_36000.subject_user_id AS score__subject
              , listing_scores_source_src_36000.listing_id AS score__listing
            FROM ***************************.fct_role_listing_scores listing_scores_source_src_36000
          ) subq_2
          WHERE subq_2.score_kind = 'cleanliness'
        ) subq_4
      ) subq_5
      ON
        subq_3.listing = subq_5.listing
      LEFT OUTER JOIN (
        -- Select: ['grade__location', 'listing']
        SELECT
          subq_7.listing
          , subq_7.grade__location
        FROM (
          -- Bind Role: location
          SELECT
            subq_6.score_kind AS score_kind__location
            , subq_6.grade AS grade__location
            , subq_6.score__score_kind AS score__score_kind__location
            , subq_6.score__grade AS score__grade__location
            , subq_6.scored_at__day AS scored_at__day__location
            , subq_6.scored_at__week AS scored_at__week__location
            , subq_6.scored_at__month AS scored_at__month__location
            , subq_6.scored_at__quarter AS scored_at__quarter__location
            , subq_6.scored_at__year AS scored_at__year__location
            , subq_6.scored_at__extract_year AS scored_at__extract_year__location
            , subq_6.scored_at__extract_quarter AS scored_at__extract_quarter__location
            , subq_6.scored_at__extract_month AS scored_at__extract_month__location
            , subq_6.scored_at__extract_day AS scored_at__extract_day__location
            , subq_6.scored_at__extract_dow AS scored_at__extract_dow__location
            , subq_6.scored_at__extract_doy AS scored_at__extract_doy__location
            , subq_6.score__scored_at__day AS score__scored_at__day__location
            , subq_6.score__scored_at__week AS score__scored_at__week__location
            , subq_6.score__scored_at__month AS score__scored_at__month__location
            , subq_6.score__scored_at__quarter AS score__scored_at__quarter__location
            , subq_6.score__scored_at__year AS score__scored_at__year__location
            , subq_6.score__scored_at__extract_year AS score__scored_at__extract_year__location
            , subq_6.score__scored_at__extract_quarter AS score__scored_at__extract_quarter__location
            , subq_6.score__scored_at__extract_month AS score__scored_at__extract_month__location
            , subq_6.score__scored_at__extract_day AS score__scored_at__extract_day__location
            , subq_6.score__scored_at__extract_dow AS score__scored_at__extract_dow__location
            , subq_6.score__scored_at__extract_doy AS score__scored_at__extract_doy__location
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
              , EXTRACT(isodow FROM listing_scores_source_src_36000.scored_at) AS scored_at__extract_dow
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
              , EXTRACT(isodow FROM listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_dow
              , EXTRACT(doy FROM listing_scores_source_src_36000.scored_at) AS score__scored_at__extract_doy
              , listing_scores_source_src_36000.score_id AS score
              , listing_scores_source_src_36000.subject_user_id AS subject
              , listing_scores_source_src_36000.listing_id AS listing
              , listing_scores_source_src_36000.subject_user_id AS score__subject
              , listing_scores_source_src_36000.listing_id AS score__listing
            FROM ***************************.fct_role_listing_scores listing_scores_source_src_36000
          ) subq_6
          WHERE subq_6.score_kind = 'location'
        ) subq_7
      ) subq_8
      ON
        subq_3.listing = subq_8.listing
    ) subq_9
  ) subq_10
  GROUP BY
    subq_10.listing__grade__cleanliness
    , subq_10.listing__grade__location
) subq_11
