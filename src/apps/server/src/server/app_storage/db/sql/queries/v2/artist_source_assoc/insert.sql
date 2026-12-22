INSERT INTO "artist_source_assoc" (
  "source_id"
  , "artist_id"
  , "artist_id_of_source"
)
VALUES (
  (
    SELECT "source_id" 
    FROM "sources" 
    WHERE "source_code" = :source_code
  )
  , :artist_id
  , :artist_id_of_source
)
;
