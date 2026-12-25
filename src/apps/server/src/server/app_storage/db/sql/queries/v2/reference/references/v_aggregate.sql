CREATE VIEW IF NOT EXISTS "references_agg_v" AS
  SELECT 
    "references"."reference_type" AS reference__reference_type
    , "references"."reference_description" AS reference__reference_description
    , "references"."reference_url" AS reference__reference_url
    , "reference_artwork_assoc"."artwork_id" AS reference__artwork_id
  FROM "references"
  JOIN "reference_artwork_assoc"
    ON "reference_artwork_assoc"."reference_id" = "references"."reference_id"
;
