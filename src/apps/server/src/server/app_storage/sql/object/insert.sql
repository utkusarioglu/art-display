INSERT INTO "object" 
  ("content_type", "size")
VALUES 
  (:content_type, :size)
RETURNING
  "object_id", "record_date"
;
