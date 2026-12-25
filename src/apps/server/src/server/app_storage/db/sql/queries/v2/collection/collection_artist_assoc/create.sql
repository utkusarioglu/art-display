CREATE TABLE IF NOT EXISTS "collection_artist_assoc" (
  "collection_artist_assoc_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP
  , "artist_id" INTEGER REFERENCES "artists"("artist_id")
  , "collection_id" INTEGER REFERENCES "collections"("collection_id")
)
;
