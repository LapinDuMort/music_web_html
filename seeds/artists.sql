DROP TABLE IF EXISTS artists;
CREATE TABLE IF NOT EXISTS artists(artist_id SERIAL PRIMARY KEY, name VARCHAR(255), genre VARCHAR(255));
INSERT INTO artists(name, genre) VALUES('Pixies', 'Rock'),('ABBA', 'Disco'),('Nina Simone', 'Blues'),('Gil Scott Heron', 'Poetry'), ('Against Me!', 'Punk');