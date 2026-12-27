CREATE TABLE IF NOT EXISTS "styles" (
  "style_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP
  , "normalized_name" TEXT NOT NULL UNIQUE
)
;
