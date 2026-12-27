CREATE VIEW IF NOT EXISTS "artwork_venue_assoc__agg_v" AS
  SELECT 
    "artworks"."artwork_id" AS "artwork_id"
    , "venue_id" AS "artwork_venue_assoc_v__venue_id"
    , "normalized_name" AS "artwork_venue_assoc_v__normalized_name"
  FROM "venues"
  JOIN "artwork_venue_assoc" USING ("venue_id")
  JOIN "artworks" USING ("artwork_id")
  ;
