CREATE TABLE IF NOT EXISTS "source_raw_data" (
  "source_raw_data_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP
  , "source_id" INTEGER REFERENCES "sources"("source_id")

  -- application/json text/plain etc
  , "content_type" TEXT NOT NULL

  -- artist, artwork, artist list etc
  , "data_type" TEXT NOT NULL

  -- actual data
  , "raw_data" BLOB
)
;
