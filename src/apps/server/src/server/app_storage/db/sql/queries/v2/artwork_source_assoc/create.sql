CREATE TABLE IF NOT EXISTS "artwork_source_assoc" (
  "artwork_source_assoc_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP

  , "source_id" INTEGER 
      REFERENCES "sources"("source_id")
  , "artwork_id" INTEGER 
      REFERENCES "artwork"("artwork_id")
  , "source_raw_data_id" INTEGER
      REFERENCES "source_raw_data"("source_raw_data_id")

  -- id that the source has given to the data it stores
  -- this data is not meaningful to this application but it is 
  -- meaningful to the source
  , "source_artwork_id" TEXT
  , "source_download_url" TEXT NOT NULL
  , "source_page_url" TEXT
)
;
