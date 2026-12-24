CREATE TABLE IF NOT EXISTS "artists" (
  "artist_id" INTEGER PRIMARY KEY
  , "created_at" DATE DEFAULT CURRENT_TIMESTAMP
  , "full_name" TEXT NOT NULL
  -- THESE ARE NEW
  , "date_birth" DATE
  -- , "date_birth_str" TEXT
  , "date_death" DATE
  -- , "date_death_str" TEXT
  -- image url
  -- wikipedia url
  -- dictionaries
  -- periods
  -- series
  , "date_active_years_start" DATE
  , "date_active_years_end" DATE
  , "biography" TEXT
  , "gender" TEXT
  , "original_name" TEXT
  -- related artists
  
  -- these were suggested by chatgpt
  -- person, collective, company
  , "entity_type" TEXT DEFAULT "person"
  , "location_birth" TEXT
  , "location_death" TEXT
)
;



-- CREATE TABLE artists (
--     -- Internal identity
--     "artist_id"             INTEGER PRIMARY KEY,

--     -- Basic identity
--     "name"                  TEXT NOT NULL,
--     "original_name"         TEXT,
--     "sort_name"             TEXT,
--     "description"           TEXT,
--     "biography"             TEXT,

--     -- Creator classification
--     "entity_type"           TEXT DEFAULT 'person',
--     -- person, collective, studio, workshop, anonymous...

--     -- Personal information
--     "gender"                TEXT,
--     "birth_date"            TEXT,
--     "death_date"            TEXT,
--     "birth_year"            INTEGER,
--     "death_year"            INTEGER,
--     "birth_date_precision"  TEXT,
--     "death_date_precision"  TEXT,

--     -- Life locations
--     "birth_place"           TEXT,
--     "birth_country"         TEXT,
--     "death_place"           TEXT,
--     "death_country"         TEXT,

--     -- Artistic activity
--     "active_year_start"     INTEGER,
--     "active_year_end"       INTEGER,

--     -- Portrait / representative image
--     "object_id"             INTEGER REFERENCES objects(id),

--     -- Application metadata
--     "created_at"            TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
--     "updated_at"            TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
-- );

-- CREATE INDEX idx_artists_name
-- ON artists(name);

-- CREATE INDEX idx_artists_birth_year
-- ON artists(birth_year);

-- CREATE INDEX idx_artists_death_year
-- ON artists(death_year);

-- CREATE INDEX idx_artists_entity_type
-- ON artists(entity_type);
