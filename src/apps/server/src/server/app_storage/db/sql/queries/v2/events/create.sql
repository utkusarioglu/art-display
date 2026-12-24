CREATE TABLE IF NOT EXISTS "events" (
  "event_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP
  , "event_type" TEXT NOT NULL
  , "details" BLOB
)
