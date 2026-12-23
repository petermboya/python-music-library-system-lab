class Song:
    """Represents a song and keeps library-wide statistics."""

    # Class attributes shared by every Song
    count = 0
    genres = []
    artists = []
    genre_count = {}
    artists_count = {}

    def __init__(self, name, artist, genre):
        # Instance attributes for this particular song
        self.name = name
        self.artist = artist
        self.genre = genre

        # Update the library-wide statistics whenever a song is created
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artists_count(artist)

    @classmethod
    def add_song_to_count(cls):
        # Increase the total number of songs by one
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        # Keep only unique genres
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        # Keep only unique artists
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        # Count songs per genre, starting at 1 for a new genre
        if genre in cls.genre_count:
            cls.genre_count[genre] += 1
        else:
            cls.genre_count[genre] = 1

    @classmethod
    def add_to_artists_count(cls, artist):
        # Count songs per artist, starting at 1 for a new artist
        if artist in cls.artists_count:
            cls.artists_count[artist] += 1
        else:
            cls.artists_count[artist] = 1