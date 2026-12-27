CREATE TABLE IF NOT EXISTS "artwork_tag_assoc" (
  "artwork_tag_assoc_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP
  , "artwork_id" INTEGER REFERENCES "artworks"("artwork_id")
  , "tag_id" INTEGER REFERENCES "tags"("tag_id") 
  , UNIQUE ("artwork_id", "tag_id")
)
;
