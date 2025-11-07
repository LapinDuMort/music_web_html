from lib.artist import Artist
from lib.artist_repository import ArtistRepository

def test_get_all_artists(db_connection):
    db_connection.seed('seeds/artists.sql')
    repository = ArtistRepository(db_connection)
    assert repository.all() == [Artist(1, 'Pixies', 'Rock'), Artist(2, 'ABBA', 'Disco'), Artist(3, 'Nina Simone', 'Blues'), Artist(4, 'Gil Scott Heron', 'Poetry'), Artist(5, 'Against Me!', 'Punk')]

def test_add_new_artist(db_connection):
    db_connection.seed('seeds/artists.sql')
    repository = ArtistRepository(db_connection)
    new_artist = Artist(None, 'MF DOOM', 'Hip-Hop')
    repository.add(new_artist)
    assert repository.all() == [Artist(1, 'Pixies', 'Rock'), Artist(2, 'ABBA', 'Disco'), Artist(3, 'Nina Simone', 'Blues'), Artist(4, 'Gil Scott Heron', 'Poetry'), Artist(5, 'Against Me!', 'Punk'), Artist(6, 'MF DOOM', 'Hip-Hop')]
