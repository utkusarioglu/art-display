CREATE TABLE IF NOT EXISTS "collection_source_assoc" (
  "collection_source_assoc_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP

  , "source_id" INTEGER 
      REFERENCES "sources"("source_id")
  , "collection_id" INTEGER 
      REFERENCES "collection"("collection_id")
)
;
