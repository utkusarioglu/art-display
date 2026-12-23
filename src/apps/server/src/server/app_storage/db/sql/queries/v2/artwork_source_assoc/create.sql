CREATE TABLE IF NOT EXISTS "artwork_source_assoc" (
  "artwork_source_assoc_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP
  , "source_id" INTEGER REFERENCES "sources"("source_id")
  , "artwork_id" INTEGER REFERENCES "artwork"("artwork_id")
  , "artwork_id_of_source" TEXT
  , "source_download_url" TEXT NOT NULL
  , "source_page_url" TEXT
)
;
