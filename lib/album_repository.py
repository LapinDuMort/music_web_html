from lib.album import Album
class AlbumRepository:

    def __init__(self, connection):
        self._connection = connection

    def all(self):
        rows = self._connection.execute('SELECT * from albums')
        albums = []
        for row in rows:
            item = Album(row["id"], row["title"], row["release_year"])
            albums.append(item)
        return albums
    
    def add(self, album):
        self._connection.execute('INSERT INTO albums (title, release_year) VALUES (%s, %s)', [
                                album.title, album.release_year])
        return None
    
    def find(self, album_id):
        rows = self._connection.execute(
            'SELECT * from albums WHERE id = %s', [album_id])
        row = rows[0]
        return Album(row["id"], row["title"], row["release_year"])