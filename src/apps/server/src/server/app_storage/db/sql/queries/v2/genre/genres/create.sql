CREATE TABLE IF NOT EXISTS "genres" (
  "genre_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP
  , "normalized_name" TEXT NOT NULL UNIQUE
)
;
