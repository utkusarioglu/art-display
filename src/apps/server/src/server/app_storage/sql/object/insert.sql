INSERT INTO "object" 
  ("content_type", "extname", "size", "hash")
VALUES 
  (:content_type, :extname, :size, :hash)
RETURNING
  "object_id", "key", "record_date"
;
