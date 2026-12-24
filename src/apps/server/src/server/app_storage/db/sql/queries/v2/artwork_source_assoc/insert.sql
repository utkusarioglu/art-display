INSERT INTO "artwork_source_assoc" (
  "source_id"
  , "artwork_id"
  -- , "source_meta_id"
  -- , "source_artwork_id"
  -- , "source_download_url"
  -- , "source_page_url"
)
VALUES 
(
  (
    SELECT "source_id" 
    FROM "sources" 
    WHERE "source_code" = :source_code
  )
  , :artwork_id
  -- , :source_meta_id
  -- , :source_artwork_id
  -- , :source_download_url
  -- , :source_page_url
)
;
