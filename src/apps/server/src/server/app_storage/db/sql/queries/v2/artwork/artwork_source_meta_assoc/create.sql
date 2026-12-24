CREATE TABLE IF NOT EXISTS "artwork_source_meta_assoc" (
  "artwork_source_meta_assoc_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP

  , "artwork_id" INTEGER 
      REFERENCES "artwork"("artwork_id")
  , "source_meta_id" INTEGER
      REFERENCES "source_meta"("source_meta_id")
)
;
