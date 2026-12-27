CREATE VIEW IF NOT EXISTS "json_group_of_artwork_id_agg_v" AS
  SELECT 
    "artwork_id"
    , json_group_array(
      json_object(
        'genre_id', artwork_genre_assoc_v__genre_id
        , 'normalized_name', artwork_genre_assoc_v__normalized_name
      )
      ORDER BY "normalized_name"
    ) AS "genres"
  FROM "artwork_genre_assoc_agg_v"
  GROUP BY "artwork_id"
;
