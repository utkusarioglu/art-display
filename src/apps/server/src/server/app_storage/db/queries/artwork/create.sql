
CREATE TABLE artworks (
    -- Internal identity
    "artwork_id"          INTEGER PRIMARY KEY,

    -- External identities
    "artist_id"           INTEGER REFERENCES artists(id),
    "external_id"         TEXT, -- Id that has meaning for the source
    "source_id"           TEXT NOT NULL, -- internal id for the source
    "object_id"           INTEGER REFERENCES objects(id),

    -- Basic identification
    "title"               TEXT NOT NULL,
    "alternate_title"     TEXT,
    "original_title"      TEXT,
    "description"         TEXT,
    "inscription"         TEXT,
    "signature"           TEXT,

    -- Classification
    "work_type"           TEXT,  -- painting, sculpture, photograph, drawing...
    "classification"      TEXT,  -- fine art, decorative art, applied art...
    "genre"               TEXT,
    "subject"             TEXT,
    "style"               TEXT,
    "movement"            TEXT,

    -- Creation and dating
    "creation_date"       TEXT,  -- Human-readable date, e.g. "circa 1890"
    "creation_year"       INTEGER,
    "creation_year_end"   INTEGER,  -- For date ranges
    "date_precision"      TEXT,  -- year, decade, century, approximate...
    "period"              TEXT,
    "series"              TEXT,

    -- Physical characteristics
    "medium"              TEXT,  -- Oil on canvas, silver gelatin print...
    "materials"           TEXT,  -- Materials used
    "support"             TEXT,  -- Canvas, paper, wood, metal...
    "technique"           TEXT,
    "height_cm"           REAL,
    "width_cm"            REAL,
    "depth_cm"            REAL,
    "diameter_cm"         REAL,
    "weight_g"            REAL,
    "dimensions_note"     TEXT,

    -- Edition and production
    "edition_number"      TEXT,
    "edition_total"       INTEGER,
    "production_method"   TEXT,
    "is_unique"           INTEGER,  -- Boolean: 0 or 1
    "is_part_of_series"   INTEGER,  -- Boolean: 0 or 1

    -- Creation location
    "creation_location"   TEXT,
    "creation_country"    TEXT,

    -- Current location / ownership
    "current_location"    TEXT,
    "current_country"     TEXT,
    "institution"         TEXT,
    "collection"          TEXT,
    "accession_number"    TEXT,
    "provenance"          TEXT,

    -- Exhibition and publication
    "exhibition_history"  TEXT,
    "publication_history" TEXT,

    -- Rights and legal information
    "copyright"           TEXT,
    "license"             TEXT,
    "rights_holder"       TEXT,
    "is_public_domain"    INTEGER,

    -- External references
    "source_url"          TEXT,
    -- "artist_url"          TEXT,
    -- canonical_url       TEXT,

    -- Source metadata
    "source_created_at"   TEXT,
    "source_updated_at"   TEXT,
    "source_payload"      TEXT,  -- Original JSON, if desired

    -- Application metadata
    "created_at"          TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updated_at"          TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE UNIQUE INDEX idx_artworks_source
ON artworks(source_name, source_id);

CREATE INDEX idx_artworks_artist
ON artworks(artist_id);

CREATE INDEX idx_artworks_object
ON artworks(object_id);

CREATE INDEX idx_artworks_type
ON artworks(work_type);

CREATE INDEX idx_artworks_title
ON artworks(title);
