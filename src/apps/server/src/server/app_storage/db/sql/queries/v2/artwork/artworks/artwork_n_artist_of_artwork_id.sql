SELECT * 
FROM artworks_agg_v AS a
JOIN artists_agg_v AS t ON t.artist__artist_id = a.artwork__artist_id
WHERE a.artwork__artwork_id = :artwork_id
;
