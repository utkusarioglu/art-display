INSERT INTO "artworks" (
  "title"
  , "description"
  , "start_date"
  , "completion_date"
  , "width"
  , "height"
  , "current_location"
  , "creation_location"
  , "art_type"
)
VALUES (
  :title
  , :description
  , :start_date
  , :completion_date
  , :width
  , :height
  , :current_location
  , :creation_location
  , :art_type
)
RETURNING
  "artwork_id"
