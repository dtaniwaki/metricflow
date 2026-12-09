test_name: test_dimension_only_query_with_only_roles
test_filename: test_role_rendering.py
sql_engine: Trino
---
-- Write to DataTable
SELECT
  subq_9.listing__grade___cleanliness
  , subq_9.listing__grade___location
FROM (
  -- Select: ['listing__grade___cleanliness', 'listing__grade___location']
  SELECT
    subq_8.listing__grade___cleanliness
    , subq_8.listing__grade___location
  FROM (
    -- Select: ['listing__grade___cleanliness', 'listing__grade___location']
    SELECT
      subq_7.listing__grade___cleanliness
      , subq_7.listing__grade___location
    FROM (
      -- Join Standard Outputs
      SELECT
        subq_6.grade___location AS listing__grade___location
        , subq_3.scored_at__day___cleanliness AS scored_at__day___cleanliness
        , subq_3.subject__scored_at__day___cleanliness AS subject__scored_at__day___cleanliness
        , subq_3.listing__scored_at__day___cleanliness AS listing__scored_at__day___cleanliness
        , subq_3.scored_at__week___cleanliness AS scored_at__week___cleanliness
        , subq_3.subject__scored_at__week___cleanliness AS subject__scored_at__week___cleanliness
        , subq_3.listing__scored_at__week___cleanliness AS listing__scored_at__week___cleanliness
        , subq_3.scored_at__month___cleanliness AS scored_at__month___cleanliness
        , subq_3.subject__scored_at__month___cleanliness AS subject__scored_at__month___cleanliness
        , subq_3.listing__scored_at__month___cleanliness AS listing__scored_at__month___cleanliness
        , subq_3.scored_at__quarter___cleanliness AS scored_at__quarter___cleanliness
        , subq_3.subject__scored_at__quarter___cleanliness AS subject__scored_at__quarter___cleanliness
        , subq_3.listing__scored_at__quarter___cleanliness AS listing__scored_at__quarter___cleanliness
        , subq_3.scored_at__year___cleanliness AS scored_at__year___cleanliness
        , subq_3.subject__scored_at__year___cleanliness AS subject__scored_at__year___cleanliness
        , subq_3.listing__scored_at__year___cleanliness AS listing__scored_at__year___cleanliness
        , subq_3.scored_at__extract_year___cleanliness AS scored_at__extract_year___cleanliness
        , subq_3.subject__scored_at__extract_year___cleanliness AS subject__scored_at__extract_year___cleanliness
        , subq_3.listing__scored_at__extract_year___cleanliness AS listing__scored_at__extract_year___cleanliness
        , subq_3.scored_at__extract_quarter___cleanliness AS scored_at__extract_quarter___cleanliness
        , subq_3.subject__scored_at__extract_quarter___cleanliness AS subject__scored_at__extract_quarter___cleanliness
        , subq_3.listing__scored_at__extract_quarter___cleanliness AS listing__scored_at__extract_quarter___cleanliness
        , subq_3.scored_at__extract_month___cleanliness AS scored_at__extract_month___cleanliness
        , subq_3.subject__scored_at__extract_month___cleanliness AS subject__scored_at__extract_month___cleanliness
        , subq_3.listing__scored_at__extract_month___cleanliness AS listing__scored_at__extract_month___cleanliness
        , subq_3.scored_at__extract_day___cleanliness AS scored_at__extract_day___cleanliness
        , subq_3.subject__scored_at__extract_day___cleanliness AS subject__scored_at__extract_day___cleanliness
        , subq_3.listing__scored_at__extract_day___cleanliness AS listing__scored_at__extract_day___cleanliness
        , subq_3.scored_at__extract_dow___cleanliness AS scored_at__extract_dow___cleanliness
        , subq_3.subject__scored_at__extract_dow___cleanliness AS subject__scored_at__extract_dow___cleanliness
        , subq_3.listing__scored_at__extract_dow___cleanliness AS listing__scored_at__extract_dow___cleanliness
        , subq_3.scored_at__extract_doy___cleanliness AS scored_at__extract_doy___cleanliness
        , subq_3.subject__scored_at__extract_doy___cleanliness AS subject__scored_at__extract_doy___cleanliness
        , subq_3.listing__scored_at__extract_doy___cleanliness AS listing__scored_at__extract_doy___cleanliness
        , subq_3.score__scored_at__day___cleanliness AS score__scored_at__day___cleanliness
        , subq_3.score__scored_at__week___cleanliness AS score__scored_at__week___cleanliness
        , subq_3.score__scored_at__month___cleanliness AS score__scored_at__month___cleanliness
        , subq_3.score__scored_at__quarter___cleanliness AS score__scored_at__quarter___cleanliness
        , subq_3.score__scored_at__year___cleanliness AS score__scored_at__year___cleanliness
        , subq_3.score__scored_at__extract_year___cleanliness AS score__scored_at__extract_year___cleanliness
        , subq_3.score__scored_at__extract_quarter___cleanliness AS score__scored_at__extract_quarter___cleanliness
        , subq_3.score__scored_at__extract_month___cleanliness AS score__scored_at__extract_month___cleanliness
        , subq_3.score__scored_at__extract_day___cleanliness AS score__scored_at__extract_day___cleanliness
        , subq_3.score__scored_at__extract_dow___cleanliness AS score__scored_at__extract_dow___cleanliness
        , subq_3.score__scored_at__extract_doy___cleanliness AS score__scored_at__extract_doy___cleanliness
        , subq_3.score AS score
        , subq_3.subject AS subject
        , subq_3.listing AS listing
        , subq_3.score__subject AS score__subject
        , subq_3.score__listing AS score__listing
        , subq_3.grade___cleanliness AS grade___cleanliness
        , subq_3.subject__grade___cleanliness AS subject__grade___cleanliness
        , subq_3.listing__grade___cleanliness AS listing__grade___cleanliness
        , subq_3.score__grade___cleanliness AS score__grade___cleanliness
      FROM (
        -- Bind Role: cleanliness
        SELECT
          subq_2.grade AS grade___cleanliness
          , subq_2.grade AS subject__grade___cleanliness
          , subq_2.grade AS listing__grade___cleanliness
          , subq_2.score__grade AS score__grade___cleanliness
          , subq_2.scored_at__day AS scored_at__day___cleanliness
          , subq_2.scored_at__day AS subject__scored_at__day___cleanliness
          , subq_2.scored_at__day AS listing__scored_at__day___cleanliness
          , subq_2.scored_at__week AS scored_at__week___cleanliness
          , subq_2.scored_at__week AS subject__scored_at__week___cleanliness
          , subq_2.scored_at__week AS listing__scored_at__week___cleanliness
          , subq_2.scored_at__month AS scored_at__month___cleanliness
          , subq_2.scored_at__month AS subject__scored_at__month___cleanliness
          , subq_2.scored_at__month AS listing__scored_at__month___cleanliness
          , subq_2.scored_at__quarter AS scored_at__quarter___cleanliness
          , subq_2.scored_at__quarter AS subject__scored_at__quarter___cleanliness
          , subq_2.scored_at__quarter AS listing__scored_at__quarter___cleanliness
          , subq_2.scored_at__year AS scored_at__year___cleanliness
          , subq_2.scored_at__year AS subject__scored_at__year___cleanliness
          , subq_2.scored_at__year AS listing__scored_at__year___cleanliness
          , subq_2.scored_at__extract_year AS scored_at__extract_year___cleanliness
          , subq_2.scored_at__extract_year AS subject__scored_at__extract_year___cleanliness
          , subq_2.scored_at__extract_year AS listing__scored_at__extract_year___cleanliness
          , subq_2.scored_at__extract_quarter AS scored_at__extract_quarter___cleanliness
          , subq_2.scored_at__extract_quarter AS subject__scored_at__extract_quarter___cleanliness
          , subq_2.scored_at__extract_quarter AS listing__scored_at__extract_quarter___cleanliness
          , subq_2.scored_at__extract_month AS scored_at__extract_month___cleanliness
          , subq_2.scored_at__extract_month AS subject__scored_at__extract_month___cleanliness
          , subq_2.scored_at__extract_month AS listing__scored_at__extract_month___cleanliness
          , subq_2.scored_at__extract_day AS scored_at__extract_day___cleanliness
          , subq_2.scored_at__extract_day AS subject__scored_at__extract_day___cleanliness
          , subq_2.scored_at__extract_day AS listing__scored_at__extract_day___cleanliness
          , subq_2.scored_at__extract_dow AS scored_at__extract_dow___cleanliness
          , subq_2.scored_at__extract_dow AS subject__scored_at__extract_dow___cleanliness
          , subq_2.scored_at__extract_dow AS listing__scored_at__extract_dow___cleanliness
          , subq_2.scored_at__extract_doy AS scored_at__extract_doy___cleanliness
          , subq_2.scored_at__extract_doy AS subject__scored_at__extract_doy___cleanliness
          , subq_2.scored_at__extract_doy AS listing__scored_at__extract_doy___cleanliness
          , subq_2.score__scored_at__day AS score__scored_at__day___cleanliness
          , subq_2.score__scored_at__week AS score__scored_at__week___cleanliness
          , subq_2.score__scored_at__month AS score__scored_at__month___cleanliness
          , subq_2.score__scored_at__quarter AS score__scored_at__quarter___cleanliness
          , subq_2.score__scored_at__year AS score__scored_at__year___cleanliness
          , subq_2.score__scored_at__extract_year AS score__scored_at__extract_year___cleanliness
          , subq_2.score__scored_at__extract_quarter AS score__scored_at__extract_quarter___cleanliness
          , subq_2.score__scored_at__extract_month AS score__scored_at__extract_month___cleanliness
          , subq_2.score__scored_at__extract_day AS score__scored_at__extract_day___cleanliness
          , subq_2.score__scored_at__extract_dow AS score__scored_at__extract_dow___cleanliness
          , subq_2.score__scored_at__extract_doy AS score__scored_at__extract_doy___cleanliness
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
        ) subq_2
        WHERE subq_2.score_kind = 'cleanliness'
      ) subq_3
      FULL OUTER JOIN (
        -- Select: ['grade___location', 'listing']
        SELECT
          subq_5.listing
          , subq_5.grade___location
        FROM (
          -- Bind Role: location
          SELECT
            subq_4.grade AS grade___location
            , subq_4.grade AS subject__grade___location
            , subq_4.grade AS listing__grade___location
            , subq_4.score__grade AS score__grade___location
            , subq_4.scored_at__day AS scored_at__day___location
            , subq_4.scored_at__day AS subject__scored_at__day___location
            , subq_4.scored_at__day AS listing__scored_at__day___location
            , subq_4.scored_at__week AS scored_at__week___location
            , subq_4.scored_at__week AS subject__scored_at__week___location
            , subq_4.scored_at__week AS listing__scored_at__week___location
            , subq_4.scored_at__month AS scored_at__month___location
            , subq_4.scored_at__month AS subject__scored_at__month___location
            , subq_4.scored_at__month AS listing__scored_at__month___location
            , subq_4.scored_at__quarter AS scored_at__quarter___location
            , subq_4.scored_at__quarter AS subject__scored_at__quarter___location
            , subq_4.scored_at__quarter AS listing__scored_at__quarter___location
            , subq_4.scored_at__year AS scored_at__year___location
            , subq_4.scored_at__year AS subject__scored_at__year___location
            , subq_4.scored_at__year AS listing__scored_at__year___location
            , subq_4.scored_at__extract_year AS scored_at__extract_year___location
            , subq_4.scored_at__extract_year AS subject__scored_at__extract_year___location
            , subq_4.scored_at__extract_year AS listing__scored_at__extract_year___location
            , subq_4.scored_at__extract_quarter AS scored_at__extract_quarter___location
            , subq_4.scored_at__extract_quarter AS subject__scored_at__extract_quarter___location
            , subq_4.scored_at__extract_quarter AS listing__scored_at__extract_quarter___location
            , subq_4.scored_at__extract_month AS scored_at__extract_month___location
            , subq_4.scored_at__extract_month AS subject__scored_at__extract_month___location
            , subq_4.scored_at__extract_month AS listing__scored_at__extract_month___location
            , subq_4.scored_at__extract_day AS scored_at__extract_day___location
            , subq_4.scored_at__extract_day AS subject__scored_at__extract_day___location
            , subq_4.scored_at__extract_day AS listing__scored_at__extract_day___location
            , subq_4.scored_at__extract_dow AS scored_at__extract_dow___location
            , subq_4.scored_at__extract_dow AS subject__scored_at__extract_dow___location
            , subq_4.scored_at__extract_dow AS listing__scored_at__extract_dow___location
            , subq_4.scored_at__extract_doy AS scored_at__extract_doy___location
            , subq_4.scored_at__extract_doy AS subject__scored_at__extract_doy___location
            , subq_4.scored_at__extract_doy AS listing__scored_at__extract_doy___location
            , subq_4.score__scored_at__day AS score__scored_at__day___location
            , subq_4.score__scored_at__week AS score__scored_at__week___location
            , subq_4.score__scored_at__month AS score__scored_at__month___location
            , subq_4.score__scored_at__quarter AS score__scored_at__quarter___location
            , subq_4.score__scored_at__year AS score__scored_at__year___location
            , subq_4.score__scored_at__extract_year AS score__scored_at__extract_year___location
            , subq_4.score__scored_at__extract_quarter AS score__scored_at__extract_quarter___location
            , subq_4.score__scored_at__extract_month AS score__scored_at__extract_month___location
            , subq_4.score__scored_at__extract_day AS score__scored_at__extract_day___location
            , subq_4.score__scored_at__extract_dow AS score__scored_at__extract_dow___location
            , subq_4.score__scored_at__extract_doy AS score__scored_at__extract_doy___location
            , subq_4.score
            , subq_4.subject
            , subq_4.listing
            , subq_4.score__subject
            , subq_4.score__listing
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
          ) subq_4
          WHERE subq_4.score_kind = 'location'
        ) subq_5
      ) subq_6
      ON
        subq_3.listing = subq_6.listing
    ) subq_7
  ) subq_8
  GROUP BY
    subq_8.listing__grade___cleanliness
    , subq_8.listing__grade___location
) subq_9
