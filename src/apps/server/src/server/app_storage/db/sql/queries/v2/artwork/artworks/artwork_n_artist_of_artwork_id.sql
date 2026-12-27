SELECT * 
FROM "artwork__agg_v" AS a
JOIN "artist__agg_v" AS t USING ("artist_id")
WHERE a."artwork_id" = :artwork_id
;
