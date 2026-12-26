CREATE VIEW IF NOT EXISTS "artwork_genre_assoc_v" AS
  SELECT 
    "artworks"."artwork_id" AS "artwork_genre_assoc_v__artwork_id"
    , "normalized_name" AS "artwork_genre_assoc_v__normalized_name"
  FROM "genres"
  JOIN "artwork_genre_assoc"
    ON "artwork_genre_assoc"."genre_id" = "genres"."genre_id"
  JOIN "artworks"
    ON "artworks"."artwork_id" = "artwork_genre_assoc"."artwork_id"
  ;
