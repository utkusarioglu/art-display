CREATE TABLE IF NOT EXISTS "artist_artist_assoc" (
  "artist_artist_assoc_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP
  -- this is the source artist that relates
  -- example A learned how to paint from B, from_artist_id=A
  , "from_artist_id" INTEGER REFERENCES "artists"("artist_id")
  -- this is the artist that is being related to
  -- example A learned how to paint from B, to_artist_id=B
  , "to_artist_id" INTEGER REFERENCES "artists"("artist_id")
  -- influence, relation, collaboration, whatever influence could tie artists
  , "assoc_type" TEXT NOT NULL
)
;
