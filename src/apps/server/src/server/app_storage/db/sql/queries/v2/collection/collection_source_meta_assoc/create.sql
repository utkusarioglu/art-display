CREATE TABLE IF NOT EXISTS "collection_source_meta_assoc" (
  "collection_source_meta_assoc_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP

  , "collection_id" INTEGER 
      REFERENCES "collection"("collection_id")
  , "source_meta_id" INTEGER
      REFERENCES "source_meta"("source_meta_id")
)
;
