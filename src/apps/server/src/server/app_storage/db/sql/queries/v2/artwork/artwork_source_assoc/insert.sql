INSERT INTO "artwork_source_assoc" (
  "source_id"
  , "artwork_id"
)
VALUES 
(
  (
    SELECT "source_id" 
    FROM "sources" 
    WHERE "source_code" = :source_code
  )
  , :artwork_id
)
;
