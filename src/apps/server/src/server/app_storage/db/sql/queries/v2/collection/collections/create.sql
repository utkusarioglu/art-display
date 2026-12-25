-- maybe a references table for links such as:
-- wikipedia, wikiart (for artists)
CREATE TABLE IF NOT EXISTS collections (
  "collection_id" INTEGER PRIMARY KEY

  -- periods, series, dictionaries
  , "collection_type" TEXT NOT NULL
  , "source_id" TEXT NOT NULL
  , "title" TEXT NOT NULL
)
