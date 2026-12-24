INSERT INTO "artists" ("full_name") 
VALUES (:full_name)
RETURNING "artist_id", "created_at"
;
