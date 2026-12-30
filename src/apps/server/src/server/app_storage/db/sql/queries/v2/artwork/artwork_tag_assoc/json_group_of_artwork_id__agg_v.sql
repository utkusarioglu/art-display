-- unfortunately this syntax doesn't work with sqlite 3.4
-- CREATE VIEW IF NOT EXISTS "artwork_tag_assoc__json_group_of_artwork_id__agg_v" AS
--   SELECT 
--     "artwork_id"
--     , json_group_array(
--       json_object(
--         'tag_id', artwork_tag_assoc_v__tag_id
--         , 'normalized_name', artwork_tag_assoc_v__normalized_name
--       )
--       ORDER BY "normalized_name"
--     ) AS "tags"
--   FROM "artwork_tag_assoc__agg_v"
--   GROUP BY "artwork_id"
-- ;

CREATE VIEW IF NOT EXISTS "artwork_tag_assoc__json_group_of_artwork_id__agg_v" AS
SELECT
  "artwork_id",
  json_group_array(
    json_object(
      'tag_id', "artwork_tag_assoc_v__tag_id",
      'normalized_name', "artwork_tag_assoc_v__normalized_name"
    )
  ) AS "tags"
FROM
  (
    SELECT
      *
    FROM
      "artwork_tag_assoc__agg_v"
    ORDER BY
      "normalized_name"
  )
GROUP BY
  "artwork_id";
