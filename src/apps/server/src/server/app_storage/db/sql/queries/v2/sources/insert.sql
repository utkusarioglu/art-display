INSERT INTO "sources" (
  "source_code"
  , "source_full_name"
  , "source_home_url"
)
VALUES (
  :source_code
  , :source_full_name
  , :source_home_url
)
ON CONFLICT DO NOTHING
RETURNING
  "source_id"
;
