INSERT INTO "source_raw_data" (
  "source_id", 
  "content_type", 
  "data_type", 
  "raw_data"
)
VALUES (
  (
    SELECT "source_id"
    FROM "sources"
    WHERE "source_code" = :source_code
  )
  , :content_type
  , :data_type
  , :raw_data
)
RETURNING "source_raw_data_id"
;
