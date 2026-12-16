INSERT INTO "object" 
  ("content_type", "extname", "size")
VALUES 
  (:content_type, :extname, :size)
RETURNING
  "object_id", "key", "record_date"
;
