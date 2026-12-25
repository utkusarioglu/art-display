INSERT INTO "collections" (
  "collection_type"
  , "title"
)
VALUES 
  (
    :collection_type
    , :title
  )
RETURNING
  "collection_id"
;
