CREATE TABLE IF NOT EXISTS "artwork_artist_assoc" (
  "artwork_artist_assoc_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP
  , "artist_id" INTEGER REFERENCES "artists"("artist_id")
  , "artwork_id" INTEGER REFERENCES "artwork"("artwork_id")
)
;
