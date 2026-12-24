CREATE TABLE IF NOT EXISTS "sources" (
  "source_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP

  -- wikiart, art_search, picsum etc
  , "source_code" TEXT NOT NULL UNIQUE
  -- proper name of the source
  , "source_full_name" TEXT NOT NULL
  -- wikiart.org, artsearch.org
  , "source_home_url" TEXT NOT NULL
)
;
