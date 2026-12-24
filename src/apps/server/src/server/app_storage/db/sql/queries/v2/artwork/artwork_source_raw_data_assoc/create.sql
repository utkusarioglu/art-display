CREATE TABLE IF NOT EXISTS "artwork_source_raw_data_assoc" (
  "artwork_source_raw_data_assoc" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP

  , "artwork_id" INTEGER 
    REFERENCES "artworks"("artwork_id")
  , "source_raw_data_id" INTEGER 
    REFERENCES "source_raw_data"("source_raw_data_id")
)
;
