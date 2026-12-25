INSERT INTO "references" (
  "reference_type"
  , "reference_description"
  , "reference_url"
)
VALUES
  (
    :reference_type
    , :reference_description
    , :reference_url
  )
RETURNING
  "reference_id"
;
