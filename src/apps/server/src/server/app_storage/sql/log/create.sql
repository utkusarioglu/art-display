CREATE TABLE "logs" (
  "log_id" INTEGER PRIMARY KEY
  , "record_date" DATE DEFAULT CURRENT_TIMESTAMP
  , "event" TEXT NOT NULL
  , "details" TEXT
)
