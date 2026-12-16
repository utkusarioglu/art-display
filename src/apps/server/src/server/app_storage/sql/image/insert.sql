INSERT INTO "images" 
  (
    "object_id"
    , "download_url"
    , "source_url"
    , "artist"
    , "title"
    , "description"
    , "start_date"
    , "completion_date"
    , "width"
    , "height"
    , "current_location"
  )
VALUES
  (
    :object_id
    , :download_url
    , :source_url
    , :artist
    , :title
    , :description
    , :start_date
    , :completion_date
    , :width
    , :height
    , :current_location
  )
RETURNING
  "image_id", "record_date"
;
