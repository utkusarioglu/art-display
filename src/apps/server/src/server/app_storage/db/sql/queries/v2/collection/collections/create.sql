-- maybe a references table for links such as:
-- wikipedia, wikiart (for artists)
CREATE TABLE IF NOT EXISTS "collections" (
  "collection_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP

  -- periods, series, dictionaries, artists
  , "collection_type" TEXT NOT NULL
  , "normalized_title" TEXT NOT NULL

  , UNIQUE("collection_type", "normalized_title")
)
