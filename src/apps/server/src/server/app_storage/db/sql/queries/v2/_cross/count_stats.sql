SELECT
  ( SELECT COUNT(*) FROM "artists") AS "artist_count"
  , ( SELECT COUNT(*) FROM "artworks") AS "artwork_count" 
  , ( SELECT COUNT(*) FROM "genres") AS "genre_count" 
  , ( SELECT COUNT(*) FROM "tags") AS "tag_count" 
  , ( SELECT COUNT(*) FROM "styles") AS "style_count" 
  , ( SELECT COUNT(*) FROM "venues") AS "venue_count" 
  , ( SELECT COUNT(*) FROM "mediums") AS "medium_count" 
  , ( SELECT COUNT(*) FROM "sources") AS "source_count" 
  , ( SELECT COUNT(*) FROM "events") AS "event_count" 
  , ( SELECT COUNT(*) FROM "references") AS "reference_count" 
;
