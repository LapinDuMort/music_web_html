from lib.database_connection import get_flask_database_connection
from lib.album_repository import AlbumRepository
from lib.album import Album
from lib.artist import Artist
from lib.artist_repository import ArtistRepository
from flask import request, render_template, redirect, url_for

def apply_example_routes(app):
    @app.route('/albums', methods=['POST'])
    def add_album():
        connection = get_flask_database_connection(app)
        repository = AlbumRepository(connection)
        album = Album(None, request.form['title'], request.form['release_year'])
        album = repository.add(album)
        return "Album added successfully"
    
    @app.route('/albums/<int:id>', methods=['GET'])
    def get_album(id):
        connection = get_flask_database_connection(app)
        repository = AlbumRepository(connection)
        return str(repository.find(id))
    
    @app.route('/artists', methods=['GET'])
    def get_all_artists():
        connection = get_flask_database_connection(app)
        repository = ArtistRepository(connection)
        return ", ".join(str(artist.name) for artist in repository.all())
    
    @app.route('/artists', methods=['POST'])
    def add_new_artist():
        connection = get_flask_database_connection(app)
        repository = ArtistRepository(connection)
        artist = Artist(None, request.form['name'], request.form['genre'])
        artist = repository.add(artist)
        return 'Artist added successfully'