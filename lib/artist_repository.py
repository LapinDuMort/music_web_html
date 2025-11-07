from lib.artist import Artist
class ArtistRepository:
    def __init__(self, db_connection):
        self.db_connection = db_connection

    def all(self):
        rows = self.db_connection.execute('SELECT * FROM artists')
        artists = []
        for row in rows:
            artist = Artist(row['artist_id'], row['name'], row['genre'])
            artists.append(artist)
        return artists
    
    def add(self, artist):
        self.db_connection.execute('INSERT INTO artists(name, genre) VALUES(%s, %s)', [artist.name, artist.genre])
        return None
    
    def find(self, artist_id):
        rows = self.db_connection.execute(
            'SELECT * from artists WHERE artist_id = %s', [artist_id])
        row = rows[0]
        return Artist(row["artist_id"], row["name"], row["genre"])