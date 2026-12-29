-- CREATE VIEW IF NOT EXISTS "artwork_style_assoc__json_group_of_artwork_id__agg_v" AS
--   SELECT 
--     "artwork_id"
--     , json_group_array(
--       json_object(
--         'style_id', artwork_style_assoc_v__style_id
--         , 'normalized_name', artwork_style_assoc_v__normalized_name
--       )
--       ORDER BY "normalized_name"
--     ) AS "styles"
--   FROM "artwork_style_assoc__agg_v"
--   GROUP BY "artwork_id"
-- ;


CREATE VIEW IF NOT EXISTS "artwork_style_assoc__json_group_of_artwork_id__agg_v" AS
SELECT
  "artwork_id",
  json_group_array(
    json_object(
      'style_id',
      "artwork_style_assoc_v__style_id",
      'normalized_name',
      "artwork_style_assoc_v__normalized_name"
    )
  ) AS "styles"
FROM
  (
    SELECT
      *
    FROM
      "artwork_style_assoc__agg_v"
    ORDER BY
      "normalized_name"
  )
GROUP BY
  "artwork_id";
