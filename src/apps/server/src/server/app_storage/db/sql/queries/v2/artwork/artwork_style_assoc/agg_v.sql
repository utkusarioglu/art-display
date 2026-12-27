CREATE VIEW IF NOT EXISTS "artwork_style_assoc__agg_v" AS
  SELECT 
    "artworks"."artwork_id" AS "artwork_id"
    , "style_id" AS "artwork_style_assoc_v__style_id"
    , "normalized_name" AS "artwork_style_assoc_v__normalized_name"
  FROM "styles"
  JOIN "artwork_style_assoc" USING ("style_id")
  JOIN "artworks" USING ("artwork_id")
  ;
