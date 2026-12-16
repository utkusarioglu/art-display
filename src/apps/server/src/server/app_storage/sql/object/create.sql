CREATE TABLE "object" (
  "object_id" INTEGER PRIMARY KEY
  ,"record_date" DATE DEFAULT CURRENT_TIMESTAMP
  , "content_type" TEXT NOT NULL
  , "size" INTEGER NOT NULL
)
;
