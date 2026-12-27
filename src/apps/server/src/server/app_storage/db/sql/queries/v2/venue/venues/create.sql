CREATE TABLE IF NOT EXISTS "venues" (
  "venue_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP
  , "normalized_name" TEXT NOT NULL UNIQUE
)
;
