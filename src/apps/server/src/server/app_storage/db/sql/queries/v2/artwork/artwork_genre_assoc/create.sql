CREATE TABLE IF NOT EXISTS "artwork_genre_assoc" (
  "artwork_genre_assoc_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP
  , "artwork_id" INTEGER REFERENCES "artworks"("artwork_id")
  , "genre_id" INTEGER REFERENCES "genres"("genre_id") 
  , UNIQUE ("artwork_id", "genre_id")
)
;
