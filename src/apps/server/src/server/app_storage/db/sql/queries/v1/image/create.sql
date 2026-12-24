CREATE TABLE IF NOT EXISTS "images" (
  "image_id" INTEGER PRIMARY KEY
  , "object_id" INTEGER NOT NULL
  , "record_date" DATE DEFAULT CURRENT_TIMESTAMP

  , "download_url" TEXT NOT NULL

  , "artist" TEXT
  , "title" TEXT
  , "description" TEXT

  , "start_date" INTEGER
  , "completion_date" INTEGER

  , "width" INTEGER
  , "height" INTEGER

  , "current_location" TEXT
  , "origin" TEXT

  , "source_code" TEXT
  , "source_url" TEXT 
  , "art_type" TEXT
)
;
