INSERT INTO "objects" 
  ("content_type", "extname", "size", "hash", "brightness")
VALUES 
  (:content_type, :extname, :size, :hash, :brightness)
RETURNING
  "object_id", "key"
;
