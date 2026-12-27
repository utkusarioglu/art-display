CREATE VIEW IF NOT EXISTS "collection__agg_v" AS
  SELECT 
    *
  FROM "collections"
  JOIN "collection_artist_assoc"
   ON "collection_artist_assoc"."collection_id" = "collections"."collection_id"
  -- JOIN "collection_source_assoc"
  --   ON "collection_source_assoc"."collection_id" = "collections"."collection_id"
  -- JOIN "sources"
  --   ON "sources"."source_id" = "collection_source_assoc"."source_id"
  -- JOIN "collection_source_meta_assoc"
  --   ON "collection_source_meta_assoc"."collection_id" = "collections"."collection_id"
  -- JOIN "source_meta"
  --   ON "source_meta"."source_meta_id" = "collection_source_meta_assoc"."source_meta_id"
;
