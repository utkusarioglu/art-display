CREATE VIEW IF NOT EXISTS "artwork_tag_assoc__agg_v" AS
  SELECT 
    "artworks"."artwork_id" AS "artwork_id"
    , "tag_id" AS "artwork_tag_assoc_v__tag_id"
    , "normalized_name" AS "artwork_tag_assoc_v__normalized_name"
  FROM "tags"
  JOIN "artwork_tag_assoc" USING ("tag_id")
  JOIN "artworks" USING ("artwork_id")
  ;
