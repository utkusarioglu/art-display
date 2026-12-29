-- CREATE VIEW IF NOT EXISTS "artwork_medium_assoc__json_group_of_artwork_id__agg_v" AS
--   SELECT 
--     "artwork_id"
--     , json_group_array(
--       json_object(
--         'medium_id', artwork_medium_assoc_v__medium_id
--         , 'normalized_name', artwork_medium_assoc_v__normalized_name
--       )
--       ORDER BY "normalized_name"
--     ) AS "mediums"
--   FROM "artwork_medium_assoc__agg_v"
--   GROUP BY "artwork_id"
-- ;

CREATE VIEW IF NOT EXISTS "artwork_medium_assoc__json_group_of_artwork_id__agg_v" AS
SELECT
  "artwork_id",
  json_group_array(
    json_object(
      'medium_id',
      "artwork_medium_assoc_v__medium_id",
      'normalized_name',
      "artwork_medium_assoc_v__normalized_name"
    )
  ) AS "mediums"
FROM
  (
    SELECT
      *
    FROM
      "artwork_medium_assoc__agg_v"
    ORDER BY
      "normalized_name"
  )
GROUP BY
  "artwork_id";
