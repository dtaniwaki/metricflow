test_name: test_dimension_only_query_with_only_roles
test_filename: test_role_rendering.py
sql_engine: ClickHouse
---
SELECT
  subq_9.listing__grade__cleanliness
  , subq_9.listing__grade__location
FROM (
  SELECT
    subq_8.listing__grade__cleanliness
    , subq_8.listing__grade__location
  FROM (
    SELECT
      subq_7.listing__grade__cleanliness
      , subq_7.listing__grade__location
    FROM (
      SELECT
        subq_6.grade__location AS listing__grade__location
        , subq_3.scored_at__day__cleanliness AS scored_at__day__cleanliness
        , subq_3.subject__scored_at__day__cleanliness AS subject__scored_at__day__cleanliness
        , subq_3.listing__scored_at__day__cleanliness AS listing__scored_at__day__cleanliness
        , subq_3.scored_at__week__cleanliness AS scored_at__week__cleanliness
        , subq_3.subject__scored_at__week__cleanliness AS subject__scored_at__week__cleanliness
        , subq_3.listing__scored_at__week__cleanliness AS listing__scored_at__week__cleanliness
        , subq_3.scored_at__month__cleanliness AS scored_at__month__cleanliness
        , subq_3.subject__scored_at__month__cleanliness AS subject__scored_at__month__cleanliness
        , subq_3.listing__scored_at__month__cleanliness AS listing__scored_at__month__cleanliness
        , subq_3.scored_at__quarter__cleanliness AS scored_at__quarter__cleanliness
        , subq_3.subject__scored_at__quarter__cleanliness AS subject__scored_at__quarter__cleanliness
        , subq_3.listing__scored_at__quarter__cleanliness AS listing__scored_at__quarter__cleanliness
        , subq_3.scored_at__year__cleanliness AS scored_at__year__cleanliness
        , subq_3.subject__scored_at__year__cleanliness AS subject__scored_at__year__cleanliness
        , subq_3.listing__scored_at__year__cleanliness AS listing__scored_at__year__cleanliness
        , subq_3.scored_at__extract_year__cleanliness AS scored_at__extract_year__cleanliness
        , subq_3.subject__scored_at__extract_year__cleanliness AS subject__scored_at__extract_year__cleanliness
        , subq_3.listing__scored_at__extract_year__cleanliness AS listing__scored_at__extract_year__cleanliness
        , subq_3.scored_at__extract_quarter__cleanliness AS scored_at__extract_quarter__cleanliness
        , subq_3.subject__scored_at__extract_quarter__cleanliness AS subject__scored_at__extract_quarter__cleanliness
        , subq_3.listing__scored_at__extract_quarter__cleanliness AS listing__scored_at__extract_quarter__cleanliness
        , subq_3.scored_at__extract_month__cleanliness AS scored_at__extract_month__cleanliness
        , subq_3.subject__scored_at__extract_month__cleanliness AS subject__scored_at__extract_month__cleanliness
        , subq_3.listing__scored_at__extract_month__cleanliness AS listing__scored_at__extract_month__cleanliness
        , subq_3.scored_at__extract_day__cleanliness AS scored_at__extract_day__cleanliness
        , subq_3.subject__scored_at__extract_day__cleanliness AS subject__scored_at__extract_day__cleanliness
        , subq_3.listing__scored_at__extract_day__cleanliness AS listing__scored_at__extract_day__cleanliness
        , subq_3.scored_at__extract_dow__cleanliness AS scored_at__extract_dow__cleanliness
        , subq_3.subject__scored_at__extract_dow__cleanliness AS subject__scored_at__extract_dow__cleanliness
        , subq_3.listing__scored_at__extract_dow__cleanliness AS listing__scored_at__extract_dow__cleanliness
        , subq_3.scored_at__extract_doy__cleanliness AS scored_at__extract_doy__cleanliness
        , subq_3.subject__scored_at__extract_doy__cleanliness AS subject__scored_at__extract_doy__cleanliness
        , subq_3.listing__scored_at__extract_doy__cleanliness AS listing__scored_at__extract_doy__cleanliness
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
        , subq_3.grade__cleanliness AS grade__cleanliness
        , subq_3.subject__grade__cleanliness AS subject__grade__cleanliness
        , subq_3.listing__grade__cleanliness AS listing__grade__cleanliness
        , subq_3.score__grade__cleanliness AS score__grade__cleanliness
      FROM (
        SELECT
          subq_2.grade AS grade__cleanliness
          , subq_2.grade AS subject__grade__cleanliness
          , subq_2.grade AS listing__grade__cleanliness
          , subq_2.score__grade AS score__grade__cleanliness
          , subq_2.scored_at__day AS scored_at__day__cleanliness
          , subq_2.scored_at__day AS subject__scored_at__day__cleanliness
          , subq_2.scored_at__day AS listing__scored_at__day__cleanliness
          , subq_2.scored_at__week AS scored_at__week__cleanliness
          , subq_2.scored_at__week AS subject__scored_at__week__cleanliness
          , subq_2.scored_at__week AS listing__scored_at__week__cleanliness
          , subq_2.scored_at__month AS scored_at__month__cleanliness
          , subq_2.scored_at__month AS subject__scored_at__month__cleanliness
          , subq_2.scored_at__month AS listing__scored_at__month__cleanliness
          , subq_2.scored_at__quarter AS scored_at__quarter__cleanliness
          , subq_2.scored_at__quarter AS subject__scored_at__quarter__cleanliness
          , subq_2.scored_at__quarter AS listing__scored_at__quarter__cleanliness
          , subq_2.scored_at__year AS scored_at__year__cleanliness
          , subq_2.scored_at__year AS subject__scored_at__year__cleanliness
          , subq_2.scored_at__year AS listing__scored_at__year__cleanliness
          , subq_2.scored_at__extract_year AS scored_at__extract_year__cleanliness
          , subq_2.scored_at__extract_year AS subject__scored_at__extract_year__cleanliness
          , subq_2.scored_at__extract_year AS listing__scored_at__extract_year__cleanliness
          , subq_2.scored_at__extract_quarter AS scored_at__extract_quarter__cleanliness
          , subq_2.scored_at__extract_quarter AS subject__scored_at__extract_quarter__cleanliness
          , subq_2.scored_at__extract_quarter AS listing__scored_at__extract_quarter__cleanliness
          , subq_2.scored_at__extract_month AS scored_at__extract_month__cleanliness
          , subq_2.scored_at__extract_month AS subject__scored_at__extract_month__cleanliness
          , subq_2.scored_at__extract_month AS listing__scored_at__extract_month__cleanliness
          , subq_2.scored_at__extract_day AS scored_at__extract_day__cleanliness
          , subq_2.scored_at__extract_day AS subject__scored_at__extract_day__cleanliness
          , subq_2.scored_at__extract_day AS listing__scored_at__extract_day__cleanliness
          , subq_2.scored_at__extract_dow AS scored_at__extract_dow__cleanliness
          , subq_2.scored_at__extract_dow AS subject__scored_at__extract_dow__cleanliness
          , subq_2.scored_at__extract_dow AS listing__scored_at__extract_dow__cleanliness
          , subq_2.scored_at__extract_doy AS scored_at__extract_doy__cleanliness
          , subq_2.scored_at__extract_doy AS subject__scored_at__extract_doy__cleanliness
          , subq_2.scored_at__extract_doy AS listing__scored_at__extract_doy__cleanliness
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
        ) subq_2
        WHERE subq_2.score_kind = 'cleanliness'
      ) subq_3
      LEFT OUTER JOIN (
        SELECT
          subq_5.listing
          , subq_5.grade__location
        FROM (
          SELECT
            subq_4.grade AS grade__location
            , subq_4.grade AS subject__grade__location
            , subq_4.grade AS listing__grade__location
            , subq_4.score__grade AS score__grade__location
            , subq_4.scored_at__day AS scored_at__day__location
            , subq_4.scored_at__day AS subject__scored_at__day__location
            , subq_4.scored_at__day AS listing__scored_at__day__location
            , subq_4.scored_at__week AS scored_at__week__location
            , subq_4.scored_at__week AS subject__scored_at__week__location
            , subq_4.scored_at__week AS listing__scored_at__week__location
            , subq_4.scored_at__month AS scored_at__month__location
            , subq_4.scored_at__month AS subject__scored_at__month__location
            , subq_4.scored_at__month AS listing__scored_at__month__location
            , subq_4.scored_at__quarter AS scored_at__quarter__location
            , subq_4.scored_at__quarter AS subject__scored_at__quarter__location
            , subq_4.scored_at__quarter AS listing__scored_at__quarter__location
            , subq_4.scored_at__year AS scored_at__year__location
            , subq_4.scored_at__year AS subject__scored_at__year__location
            , subq_4.scored_at__year AS listing__scored_at__year__location
            , subq_4.scored_at__extract_year AS scored_at__extract_year__location
            , subq_4.scored_at__extract_year AS subject__scored_at__extract_year__location
            , subq_4.scored_at__extract_year AS listing__scored_at__extract_year__location
            , subq_4.scored_at__extract_quarter AS scored_at__extract_quarter__location
            , subq_4.scored_at__extract_quarter AS subject__scored_at__extract_quarter__location
            , subq_4.scored_at__extract_quarter AS listing__scored_at__extract_quarter__location
            , subq_4.scored_at__extract_month AS scored_at__extract_month__location
            , subq_4.scored_at__extract_month AS subject__scored_at__extract_month__location
            , subq_4.scored_at__extract_month AS listing__scored_at__extract_month__location
            , subq_4.scored_at__extract_day AS scored_at__extract_day__location
            , subq_4.scored_at__extract_day AS subject__scored_at__extract_day__location
            , subq_4.scored_at__extract_day AS listing__scored_at__extract_day__location
            , subq_4.scored_at__extract_dow AS scored_at__extract_dow__location
            , subq_4.scored_at__extract_dow AS subject__scored_at__extract_dow__location
            , subq_4.scored_at__extract_dow AS listing__scored_at__extract_dow__location
            , subq_4.scored_at__extract_doy AS scored_at__extract_doy__location
            , subq_4.scored_at__extract_doy AS subject__scored_at__extract_doy__location
            , subq_4.scored_at__extract_doy AS listing__scored_at__extract_doy__location
            , subq_4.score__scored_at__day AS score__scored_at__day__location
            , subq_4.score__scored_at__week AS score__scored_at__week__location
            , subq_4.score__scored_at__month AS score__scored_at__month__location
            , subq_4.score__scored_at__quarter AS score__scored_at__quarter__location
            , subq_4.score__scored_at__year AS score__scored_at__year__location
            , subq_4.score__scored_at__extract_year AS score__scored_at__extract_year__location
            , subq_4.score__scored_at__extract_quarter AS score__scored_at__extract_quarter__location
            , subq_4.score__scored_at__extract_month AS score__scored_at__extract_month__location
            , subq_4.score__scored_at__extract_day AS score__scored_at__extract_day__location
            , subq_4.score__scored_at__extract_dow AS score__scored_at__extract_dow__location
            , subq_4.score__scored_at__extract_doy AS score__scored_at__extract_doy__location
            , subq_4.score
            , subq_4.subject
            , subq_4.listing
            , subq_4.score__subject
            , subq_4.score__listing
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
          ) subq_4
          WHERE subq_4.score_kind = 'location'
        ) subq_5
      ) subq_6
      ON
        subq_3.listing = subq_6.listing
    ) subq_7
  ) subq_8
  GROUP BY
    subq_8.listing__grade__cleanliness
    , subq_8.listing__grade__location
) subq_9
SETTINGS join_use_nulls = 1
