CREATE TABLE IF NOT EXISTS "artwork_medium_assoc" (
  "artwork_medium_assoc_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP
  , "artwork_id" INTEGER REFERENCES "artworks"("artwork_id")
  , "medium_id" INTEGER REFERENCES "mediums"("medium_id") 
  , UNIQUE ("artwork_id", "medium_id")
)
;
