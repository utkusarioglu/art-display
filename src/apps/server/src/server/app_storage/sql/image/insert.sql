INSERT INTO "images" 
  (
    "object_id"
    , "image_url"
    , "source_url"
    , "artist"
    , "title"
    , "description"
    , "start_date"
    , "completion_date"
    , "width"
    , "height"
  )
VALUES
  (
    :object_id
    , :image_url
    , :source_url
    , :artist
    , :title
    , :description
    , :start_date
    , :completion_date
    , :width
    , :height
  )
RETURNING
  "image_id", "record_date"
;
