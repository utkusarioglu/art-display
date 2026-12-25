CREATE TABLE IF NOT EXISTS "reference_artwork_assoc" (
  "reference_artwork_assoc_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP
  , "artwork_id" INTEGER REFERENCES "artworks"("artwork_id")
  , "reference_id" INTEGER REFERENCES "reference"("reference_id")
)
