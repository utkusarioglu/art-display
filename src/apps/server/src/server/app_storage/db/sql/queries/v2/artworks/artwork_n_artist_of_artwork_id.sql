SELECT * 
FROM artworks_joined_v AS a
JOIN artists_joined_v AS t ON t.artist__artist_id = a.artwork__artist__artist_id
WHERE a.artwork__artwork_id = :artwork_id
;
