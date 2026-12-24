SELECT 
  o."hash"
  , o."extname" 
  , o."content_type"
  , o."size"
  , o."brightness"
  , o."hash" || o."extname" AS "object_key"
  , i."source_url"
  , i."artist"
  , i."title"
  , i."description"
  , i."start_date"
  , i."completion_date"
  , i."width"
  , i."height"
  , i."current_location"
  , i."art_type"
  , i."image_id"
  , i."source_code"
  , i."origin"
FROM "images" as i
INNER JOIN "object" AS o ON o.object_id = i.object_id
WHERE i.source_code = :source_code
;
