CREATE TABLE IF NOT EXISTS "view" (
  "view_id" INTEGER PRIMARY KEY
  , "image_id" INTEGER 
  , "client" TEXT
  , "record_date" DATE DEFAULT CURRENT_TIMESTAMP
  -- , FOREIGN KEY "image_id" 
  --     REFERENCES images("image_id") 
  --     ON DELETE CASCADE 
  --     ON UPDATE CASCADE
)
;
