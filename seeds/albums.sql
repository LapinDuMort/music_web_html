DROP TABLE IF EXISTS albums;
CREATE TABLE IF NOT EXISTS albums(
    id SERIAL PRIMARY KEY,
    title VARCHAR(255),
    release_year integer
);

INSERT INTO albums(title, release_year) VALUES('Pieces of a Man', 1971), ('Meditations', 1965), ('Broken Jaw', 2021), ('Operation Doomsday', 1999);