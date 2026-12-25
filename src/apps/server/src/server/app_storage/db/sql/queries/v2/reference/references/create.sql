CREATE TABLE IF NOT EXISTS "references" (
  "reference_id" INTEGER PRIMARY KEY

  -- source_page, wikipedia, picsum etc
  , "reference_type" TEXT NOT NULL
  -- human readable description for what the link is for
  , "reference_description" TEXT 
  , "reference_url" TEXT NOT NULL
)
