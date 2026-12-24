CREATE TABLE IF NOT EXISTS "artworks" (
  "artwork_id" INTEGER PRIMARY KEY
  --ex record_date
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP 
  -- , "object_id" INTEGER NOT NULL

  -- , "download_url" TEXT NOT NULL

  -- , "artist" TEXT
  , "title" TEXT
  , "description" TEXT

  , "start_date" INTEGER
  , "completion_date" INTEGER

  , "width" INTEGER
  , "height" INTEGER

  , "current_location" TEXT
  -- ex origin
  , "creation_location" TEXT

  -- , "source_code" TEXT
  -- , "source_url" TEXT 
  , "art_type" TEXT
)
;
