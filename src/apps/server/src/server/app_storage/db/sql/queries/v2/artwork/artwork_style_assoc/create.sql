CREATE TABLE IF NOT EXISTS "artwork_style_assoc" (
  "artwork_style_assoc_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP
  , "artwork_id" INTEGER REFERENCES "artworks"("artwork_id")
  , "style_id" INTEGER REFERENCES "styles"("style_id") 
  , UNIQUE ("artwork_id", "style_id")
)
;
