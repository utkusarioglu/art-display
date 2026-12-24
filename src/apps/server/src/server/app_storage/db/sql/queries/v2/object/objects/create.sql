CREATE TABLE IF NOT EXISTS "objects" (
  "object_id" INTEGER PRIMARY KEY
  -- ex record_date
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP
  , "content_type" TEXT NOT NULL
  , "extname" TEXT
  , "size" INTEGER NOT NULL
  , "hash" TEXT NOT NULL UNIQUE
  , "brightness" FLOAT
)
;
