SELECT
  
  -- artworks
  "artworks"."artwork_id" AS artwork_id
  , "artworks"."created_at" AS artwork_created_at
  , "artworks"."title" AS artwork_title
  , "artworks"."description" AS artworks_description
  , "artworks"."start_date" AS artwork_start_date
  , "artworks"."completion_date" AS artwork_completion_date
  , "artworks"."width" AS artwork_width
  , "artworks"."height" AS artwork_height
  , "artworks"."current_location" AS artwork_current_location
  , "artworks"."creation_location" AS artwork_creation_location
  , "artworks"."art_type" AS artwork_art_type
  , "artworks"."created_at" AS artwork_created_at

  -- artists
  , "artists"."artist_id" AS artist_id
  , "artists"."full_name" AS artist_full_name
  , "artists"."created_at" AS artist_created_at

  -- objects
  , "objects"."object_id" AS object_object_id
  , "objects"."created_at" AS object_created_at
  , "objects"."content_type" AS object_content_type 
  , "objects"."extname" AS object_extname 
  , "objects"."size" AS object_size 
  , "objects"."hash" AS object_hash 
  , "objects"."brightness" AS object_brightness 
  , "objects"."created_at" AS object_created_at
  
  -- artwork source
  , artwork_sources."source_id" AS artwork_sources_source_id
  , artwork_sources."source_code" AS artwork_sources_source_code
  , artwork_sources."source_full_name" AS artwork_sources_source_full_name
  , artwork_sources."source_home_url" AS artwork_sources_source_home_url
  , artwork_sources."created_at" AS artwork_sources_created_at

  -- artwork source raw data
  , artwork_source_raw_data."created_at" AS artwork_source_raw_data_created_at
  , artwork_source_raw_data."source_id" AS artwork_source_raw_data_source_id
  , artwork_source_raw_data."content_type" AS artwork_source_raw_data_content_type
  , artwork_source_raw_data."data_type" AS artwork_source_raw_data_data_type 
  , artwork_source_raw_data."raw_data" AS artwork_source_raw_data_raw_data
  
  -- artist source raw data
  , artist_source_raw_data."created_at" AS artist_source_raw_data_created_at
  , artist_source_raw_data."source_id" AS artist_source_raw_data_source_id
  , artist_source_raw_data."content_type" AS artist_source_raw_data_content_type
  , artist_source_raw_data."data_type" AS artist_source_raw_data_data_type 
  , artist_source_raw_data."raw_data" AS artist_source_raw_data_raw_data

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
-- these relate to the artist
JOIN "artist_source_raw_data_assoc"
  ON "artist_source_raw_data_assoc"."artist_id" = "artists"."artist_id"
JOIN "source_raw_data" AS artist_source_raw_data
  ON artist_source_raw_data."source_raw_data_id" = "artist_source_raw_data_assoc"."source_raw_data_id"
JOIN "artist_source_assoc"
  ON "artist_source_assoc"."artist_id" = "artists"."artist_id"
JOIN "sources" AS artist_sources
  ON artist_sources."source_id" = "artist_source_assoc"."source_id" 
;
