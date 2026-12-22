CREATE TABLE IF NOT EXISTS "artist_source_assoc" (
  "artist_source_assoc_id" INTEGER PRIMARY KEY
  -- internal id for the source
  , "source_id" INTEGER REFERENCES "sources"("source_id")
  , "artist_id" INTEGER REFERENCES "artists"("artist_id")
  -- the id that the source uses for the artist
  , "artist_id_of_source" TEXT
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP
)
;
