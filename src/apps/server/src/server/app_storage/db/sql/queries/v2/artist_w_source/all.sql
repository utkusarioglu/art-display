SELECT *
FROM "artists"
JOIN "artist_source_assoc" AS "as" 
  ON "artists"."artist_id" = "as"."artist_id"
JOIN "sources" 
  ON "sources"."source_id" = "as"."source_id"
;
