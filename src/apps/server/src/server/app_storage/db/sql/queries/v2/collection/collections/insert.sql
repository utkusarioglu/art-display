INSERT INTO "collections" (
  "collection_type"
  , "normalized_title"
)
VALUES 
  (
    :collection_type
    , :normalized_title
  )
RETURNING
  "collection_id"
;
