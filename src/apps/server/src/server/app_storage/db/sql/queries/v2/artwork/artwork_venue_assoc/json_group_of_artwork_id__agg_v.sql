-- CREATE VIEW IF NOT EXISTS "artwork_venue_assoc__json_group_of_artwork_id__agg_v" AS
--   SELECT 
--     "artwork_id"
--     , json_group_array(
--       json_object(
--         'venue_id', artwork_venue_assoc_v__venue_id
--         , 'normalized_name', artwork_venue_assoc_v__normalized_name
--       )
--       ORDER BY "normalized_name"
--     ) AS "venues"
--   FROM "artwork_venue_assoc__agg_v"
--   GROUP BY "artwork_id"
-- ;

CREATE VIEW IF NOT EXISTS "artwork_venue_assoc__json_group_of_artwork_id__agg_v" AS
SELECT
  "artwork_id",
  json_group_array(
    json_object(
      'venue_id',
      "artwork_venue_assoc_v__venue_id",
      'normalized_name',
      "artwork_venue_assoc_v__normalized_name"
    )
  ) AS "venues"
FROM
  (
    SELECT
      *
    FROM
      "artwork_venue_assoc__agg_v"
    ORDER BY
      "normalized_name"
  )
GROUP BY
  "artwork_id";
