CREATE TABLE IF NOT EXISTS "artist_artist_assoc" (
  "artist_artist_assoc_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP
  , "source_artist_id" INTEGER REFERENCES "artists"("artist_id")
  , "target_artist_id" INTEGER REFERENCES "artists"("artist_id")
  -- influence, relation, collaboration, whatever influence could tie artists
  , "assoc_type" TEXT NOT NULL
)
;
