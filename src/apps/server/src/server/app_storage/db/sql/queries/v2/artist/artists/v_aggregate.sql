CREATE VIEW IF NOT EXISTS "artist_agg_v" AS
  SELECT 
    -- artists table
    "artists"."artist_id" AS artist__artist_id
    , "artists"."created_at" AS artist__created_at
    , "artists"."full_name" AS artist__full_name
    , "artists"."original_name" AS artist__original_name
    , "artists"."date_birth" AS artist__date_birth
    , "artists"."date_death" AS artist__date_death
    , "artists"."date_active_years_start" AS artist__date_active_years_start
    , "artists"."date_active_years_end" AS artist__date_active_years_end
    , "artists"."biography" AS artist__biography
    , "artists"."gender" AS artist__gender
    , "artists"."entity_type" AS artist__entity_type
    , "artists"."location_birth" AS artist__location_birth
    , "artists"."location_death" AS artist__location_death

    -- source raw data
    , "source_raw_data"."content_type" AS artist__source_raw_data__content_type
    , "source_raw_data"."data_type" AS artist__source_raw_data__data_type
    , "source_raw_data"."raw_data" AS artist__source_raw_data__raw_data

    -- source data
    , "sources"."source_id" AS artist__source__source_id
    , "sources"."created_at" AS artist__source__created_at
    , "sources"."source_code" AS artist__source__source_code
    , "sources"."source_full_name" AS artist__source__source_full_name
    , "sources"."source_home_url" AS artist__source__source_home_url 
  FROM "artists"
  -- JOIN "artist_artist_assoc"
  JOIN "artist_source_raw_data_assoc"
    ON "artist_source_raw_data_assoc"."artist_id" = "artists"."artist_id"
  JOIN "source_raw_data"
    ON "source_raw_data"."source_raw_data_id" = "artist_source_raw_data_assoc"."source_raw_data_id"
  JOIN "artist_source_assoc"
    ON "artist_source_assoc"."artist_id" = "artists"."artist_id"
  JOIN "sources"
    ON "sources"."source_id" = "artist_source_assoc"."source_id" 
  ;
