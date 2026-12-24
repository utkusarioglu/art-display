SELECT * 
FROM "artists"
-- JOIN "artist_artist_assoc"
JOIN "artist_source_raw_data_assoc"
  ON "artist_source_raw_data_assoc"."artist_id" = "artists"."artist_id"
JOIN "source_raw_data"
  ON "source_raw_data"."source_raw_data_id" = "artist_source_raw_data_assoc"."source_raw_data_id"
JOIN "artist_source_assoc"
  ON "artist_source_assoc"."artist_id" = "artists"."artist_id"
JOIN "sources"
  ON "sources"."source_id" = "artist_source_assoc"."source_id" 
;
