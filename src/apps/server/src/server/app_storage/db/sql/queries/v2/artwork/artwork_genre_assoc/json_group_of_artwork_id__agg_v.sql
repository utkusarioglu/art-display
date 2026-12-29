-- CREATE VIEW IF NOT EXISTS "artwork_genre_assoc__json_group_of_artwork_id__agg_v" AS
--   SELECT 
--     "artwork_id"
--     , json_group_array(
--       json_object(
--         'genre_id', artwork_genre_assoc_v__genre_id
--         , 'normalized_name', artwork_genre_assoc_v__normalized_name
--       )
--       ORDER BY "normalized_name"
--     ) AS "genres"
--   FROM "artwork_genre_assoc__agg_v"
--   GROUP BY "artwork_id"
-- ;

CREATE VIEW IF NOT EXISTS "artwork_genre_assoc__json_group_of_artwork_id__agg_v" AS
SELECT
  "artwork_id",
  json_group_array(
    json_object(
      'genre_id',
      "artwork_genre_assoc_v__artwork_id",
      'normalized_name',
      "artwork_genre_assoc_v__normalized_name"
    )
  ) AS "genres"
FROM
  (
    SELECT
      *
    FROM
      "artwork_genre_assoc__agg_v"
    ORDER BY
      "normalized_name"
  )
GROUP BY
  "artwork_id";
