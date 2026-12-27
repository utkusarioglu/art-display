CREATE VIEW IF NOT EXISTS "artwork_medium_assoc__agg_v" AS
  SELECT 
    "artworks"."artwork_id" AS "artwork_id"
    , "medium_id" AS "artwork_medium_assoc_v__medium_id"
    , "normalized_name" AS "artwork_medium_assoc_v__normalized_name"
  FROM "mediums"
  JOIN "artwork_medium_assoc" USING ("medium_id")
  JOIN "artworks" USING ("artwork_id")
  ;
