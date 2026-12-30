INSERT INTO "collections" (
  "collection_type"
  , "normalized_title"
)
VALUES 
  (
    :collection_type
    , :normalized_title
  )
ON CONFLICT ("collection_type", "normalized_title") DO NOTHING
RETURNING
  "collection_id"
;
