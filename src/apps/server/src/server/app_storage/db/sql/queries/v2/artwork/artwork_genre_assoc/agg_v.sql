CREATE VIEW IF NOT EXISTS "artwork_genre_assoc__agg_v" AS
  SELECT 
    "artworks"."artwork_id" AS "artwork_id"
    , "genre_id" AS "artwork_genre_assoc_v__genre_id"
    , "normalized_name" AS "artwork_genre_assoc_v__normalized_name"
  FROM "genres"
  JOIN "artwork_genre_assoc" USING ("genre_id")
  JOIN "artworks" USING ("artwork_id")
  ;
