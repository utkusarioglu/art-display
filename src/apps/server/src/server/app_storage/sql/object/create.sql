CREATE TABLE IF NOT EXISTS "object" (
  "object_id" INTEGER PRIMARY KEY
  ,"record_date" DATE DEFAULT CURRENT_TIMESTAMP
  , "content_type" TEXT NOT NULL
  , "extname" TEXT
  , "size" INTEGER NOT NULL
  , "hash" TEXT NOT NULL UNIQUE
  , "brightness" FLOAT
)
;
