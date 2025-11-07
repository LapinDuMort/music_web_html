from lib.artist import Artist

def test_artist_instantiate():
    artist = Artist(1, 'Gil Scott Heron')
    assert isinstance(artist, Artist)
    assert artist.id == 1
    assert artist.name == 'Gil Scott Heron'