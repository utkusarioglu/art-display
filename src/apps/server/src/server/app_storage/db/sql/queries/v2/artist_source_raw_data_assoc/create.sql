CREATE TABLE IF NOT EXISTS "artist_source_raw_data_assoc" (
  "artist_source_raw_data_assoc" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP

  , "artist_id" INTEGER 
    REFERENCES "artists"("artist_id")
  , "source_raw_data_id" INTEGER 
    REFERENCES "source_raw_data"("source_raw_data_id")
)
;
