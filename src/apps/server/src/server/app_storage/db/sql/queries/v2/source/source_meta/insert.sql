INSERT INTO "source_meta" (
  "source_external_id"
  , "source_download_url"
)
VALUES
(
  :source_external_id
  , :source_download_url
)
RETURNING 
  "source_meta_id"
;
