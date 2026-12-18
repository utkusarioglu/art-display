
-- this stores things such as genres, styles, media, tags
CREATE TABLE artwork_terms (
    "artwork_term_id"  INTEGER PRIMARY KEY,
    "artwork_id"       INTEGER NOT NULL 
      REFERENCES artworks(id) 
      ON DELETE CASCADE,
    "term_type"        TEXT NOT NULL,
    "value"            TEXT NOT NULL,

    UNIQUE ("artwork_id", "term_type", "value")
);

CREATE INDEX idx_artwork_terms_lookup
ON artwork_terms(term_type, value);
