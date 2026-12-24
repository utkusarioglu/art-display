INSERT INTO "source_meta" (
  "source_artwork_id"
  , "source_download_url"
  , "source_page_url"
)
VALUES
(
  :source_artwork_id
  , :source_download_url
  , :source_page_url
)
RETURNING 
  "source_meta_id"
;
