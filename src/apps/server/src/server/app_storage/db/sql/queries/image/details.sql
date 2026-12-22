SELECT 
  o."hash"
  , o."extname" 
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
  , i."source_code"
FROM "images" as i
INNER JOIN "object" AS o ON o.object_id = i.object_id
WHERE i.image_id = :image_id
;
