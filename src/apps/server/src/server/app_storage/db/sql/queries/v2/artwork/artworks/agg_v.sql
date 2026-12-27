CREATE VIEW IF NOT EXISTS "artwork__agg_v" AS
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

    -- objects
    , "objects"."object_id" AS artwork__object__object_id
    , "objects"."created_at" AS artwork__object__created_at
    , "objects"."content_type" AS artwork__object__content_type 
    , "objects"."extname" AS artwork__object__extname 
    , "objects"."size" AS artwork__object__size 
    , "objects"."hash" AS artwork__object__hash 
    , "objects"."brightness" AS artwork__object__brightness 
    , "objects"."created_at" AS artwork__object__created_at
    , "objects"."hash" || "objects"."extname" AS artwork__object__object_key
    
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

    -- artwork source meta
    , artwork_source_meta.source_download_url AS artwork__source_meta__source_download_url

    -- artwork artist
    , "artwork_artist_assoc"."artist_id" AS artwork__artist_id
    
    -- genres (json)
    , genres."genres" AS "artwork__genres__normalized_names_json"

    -- tags (json)
    , tags."tags" AS "artwork__tags__normalized_names_json"

    -- styles (json)
    , styles."styles" AS "artwork__styles__normalized_names_json"

    -- media (json)
    , mediums."mediums" AS "artwork__mediums__normalized_names_json"

    -- venues (galleries) (json)
    , venues."venues" AS "artwork__venues__normalized_names_json"
  FROM "artworks"

  JOIN "artwork_artist_assoc" USING ("artwork_id")

  JOIN "artwork_object_assoc" USING ("artwork_id")
  JOIN "objects" USING ("object_id")

  JOIN "artwork_source_assoc" USING ("artwork_id")
  JOIN "sources" AS artwork_sources USING ("source_id")

  JOIN "artwork_source_raw_data_assoc" USING ("artwork_id")
  JOIN "source_raw_data" AS artwork_source_raw_data USING ("source_raw_data_id")

  JOIN "artwork_source_meta_assoc" USING ("artwork_id")
  JOIN "source_meta" AS artwork_source_meta USING ("source_meta_id")

  LEFT JOIN "artwork_genre_assoc__json_group_of_artwork_id__agg_v" 
    AS genres 
    USING ("artwork_id")

  LEFT JOIN "artwork_tag_assoc__json_group_of_artwork_id__agg_v" 
    AS tags 
    USING ("artwork_id")

  LEFT JOIN "artwork_style_assoc__json_group_of_artwork_id__agg_v" 
    AS styles 
    USING ("artwork_id")

  LEFT JOIN "artwork_medium_assoc__json_group_of_artwork_id__agg_v" 
    AS mediums 
    USING ("artwork_id")

  LEFT JOIN "artwork_venue_assoc__json_group_of_artwork_id__agg_v" 
    AS venues 
    USING ("artwork_id")
  ;
