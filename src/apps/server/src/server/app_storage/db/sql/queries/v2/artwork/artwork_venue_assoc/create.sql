CREATE TABLE IF NOT EXISTS "artwork_venue_assoc" (
  "artwork_venue_assoc_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP
  , "artwork_id" INTEGER REFERENCES "artworks"("artwork_id")
  , "venue_id" INTEGER REFERENCES "venues"("venue_id") 
  , UNIQUE ("artwork_id", "venue_id")
)
;
