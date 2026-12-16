CREATE TABLE "images" (
  "image_id" INTEGER PRIMARY KEY
  , "record_date" DATE DEFAULT CURRENT_TIMESTAMP
  , "artist" TEXT
  , "title" TEXT
  , "description" TEXT
  , "start_date" INTEGER
  , "completion_date" INTEGER
  , "sourceUrl" TEXT NOT NULL
)
;

CREATE TABLE "image_object_assoc" (
  "image_id" INTEGER
  , "object_id" INTEGER
)
;
