INSERT INTO "collection_source_assoc" (
  "source_id"
  , "collection_id"
)
VALUES 
(
  (
    SELECT "source_id" 
    FROM "sources" 
    WHERE "source_code" = :source_code
  )
  , :collection_id
)
;
