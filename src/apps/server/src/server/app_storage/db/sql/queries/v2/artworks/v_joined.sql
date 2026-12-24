CREATE VIEW IF NOT EXISTS artworks_joined_v AS
  SELECT
    -- artworks
    "artworks"."artwork_id" AS artwork__artwork_id
    , "artworks"."created_at" AS artwork__created_at
    , "artworks"."title" AS artwork__title
    , "artworks"."description" AS artwork__description
    , "artworks"."start_date" AS artwork__start_date
    , "artworks"."completion_date" AS artwork__completion_date
    , "artworks"."width" AS artwork__width
    , "artworks"."height" AS artwork__height
    , "artworks"."current_location" AS artwork__current_location
    , "artworks"."creation_location" AS artwork__creation_location
    , "artworks"."art_type" AS artwork__art_type

    -- artists
    , "artists"."artist_id" AS artwork__artist__artist_id
    , "artists"."full_name" AS artwork__artist__full_name
    , "artists"."created_at" AS artwork__artist__created_at

    -- objects
    , "objects"."object_id" AS artwork__object__object_id
    , "objects"."created_at" AS artwork__object__created_at
    , "objects"."content_type" AS artwork__object__content_type 
    , "objects"."extname" AS artwork__object__extname 
    , "objects"."size" AS artwork__object__size 
    , "objects"."hash" AS artwork__object__hash 
    , "objects"."brightness" AS artwork__object__brightness 
    , "objects"."created_at" AS artwork__object__created_at
    
    -- artwork source
    , artwork_sources."source_id" AS artwork__source__source_id
    , artwork_sources."source_code" AS artwork__source__source_code
    , artwork_sources."source_full_name" AS artwork__source__source_full_name
    , artwork_sources."source_home_url" AS artwork__source__source_home_url
    , artwork_sources."created_at" AS artwork__source__created_at

    -- artwork source raw data
    , artwork_source_raw_data."created_at" AS artwork__source_raw_data__created_at
    , artwork_source_raw_data."source_id" AS artwork__source_raw_data__source_id
    , artwork_source_raw_data."content_type" AS artwork__source_raw_data__content_type
    , artwork_source_raw_data."data_type" AS artwork__source_raw_data__data_type 
    , artwork_source_raw_data."raw_data" AS artwork__source_raw_data__raw_data
    
  FROM "artworks"
  JOIN "artwork_artist_assoc" 
    ON "artwork_artist_assoc"."artwork_id" = "artworks"."artwork_id"
  JOIN "artists"
    ON "artwork_artist_assoc"."artist_id" = "artists"."artist_id"
  JOIN "artwork_object_assoc"
    ON "artwork_object_assoc"."artwork_id" = "artworks"."artwork_id"
  JOIN "objects"
    ON "artwork_object_assoc"."object_id" = "objects"."object_id"
  JOIN "artwork_source_assoc"
    ON "artwork_source_assoc"."artwork_id" = "artworks"."artwork_id"
  JOIN "sources" AS artwork_sources
    ON "artwork_source_assoc"."source_id" = artwork_sources."source_id"
  JOIN "artwork_source_raw_data_assoc"
    ON "artwork_source_raw_data_assoc"."artwork_id" = "artworks"."artwork_id"
  JOIN "source_raw_data" AS artwork_source_raw_data
    ON artwork_source_raw_data."source_raw_data_id" = "artwork_source_raw_data_assoc"."source_raw_data_id"
  ;
