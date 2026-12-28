SELECT 
  "full_name"
  , count(*) AS "artwork_count"
FROM "artists"
JOIN "artwork_artist_assoc" USING ("artist_id")
JOIN "artworks" USING ("artwork_id")
GROUP BY "artist_id"
ORDER BY "artwork_count"
LIMIT :limit; 
