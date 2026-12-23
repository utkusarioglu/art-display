CREATE TABLE IF NOT EXISTS "artwork_object_assoc" (
  "artwork_object_assoc_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP
  , "artwork_id" INTEGER REFERENCES "artworks"("artwork_id")
  , "object_id" INTEGER REFERENCES "objects"("object_id")
)
;
