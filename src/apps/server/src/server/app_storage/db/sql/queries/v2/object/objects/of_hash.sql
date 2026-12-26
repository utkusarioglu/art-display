SELECT 
  "content_type"
  , "size"
FROM "objects"
WHERE 
  "hash" = :hash
;
