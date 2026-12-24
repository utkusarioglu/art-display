INSERT INTO "artist_source_assoc" (
  "source_id"
  , "artist_id"
  , "source_artist_id"
)
VALUES (
  (
    SELECT "source_id" 
    FROM "sources" 
    WHERE "source_code" = :source_code
  )
  , :artist_id
  , :source_artist_id
)
;
