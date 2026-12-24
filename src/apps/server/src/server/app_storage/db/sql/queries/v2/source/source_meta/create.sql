CREATE TABLE IF NOT EXISTS "source_meta" (
  "source_meta_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP

  -- id that the source has given to the data it stores
  -- this data is not meaningful to this application but it is 
  -- meaningful to the source
  , "source_artwork_id" TEXT
  , "source_download_url" TEXT NOT NULL
  , "source_page_url" TEXT
)
