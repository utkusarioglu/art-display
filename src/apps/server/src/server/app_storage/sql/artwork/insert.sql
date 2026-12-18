INSERT INTO
  artworks (id, title)
VALUES
  (?, ?) ON CONFLICT(id) DO NOTHING;
