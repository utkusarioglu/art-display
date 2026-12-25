INSERT INTO "artists" (
  "full_name"
  , "original_name"
  , "date_birth"
  , "date_death"
  , "date_active_years_start"
  , "date_active_years_end"
  , "biography"
  , "gender"
  , "entity_type"
  , "location_birth"
  , "location_death"
) 
VALUES 
  (
    :full_name
    , :original_name
    , :date_birth
    , :date_death
    , :date_active_years_start
    , :date_active_years_end
    , :biography
    , :gender
    , :entity_type
    , :location_birth
    , :location_death
  )
RETURNING "artist_id"
;
