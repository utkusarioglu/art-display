INSERT INTO "genres" ("normalized_name")
VALUES (:normalized_name)
ON CONFLICT("normalized_name") DO NOTHING
;
