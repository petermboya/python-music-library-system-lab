# Music Library System

A Python lab that models songs for a music streaming service. The `Song` class stores the details of each song and keeps library-wide statistics using class attributes and class methods.

## Features

Each `Song` has three instance attributes:

- `name`: the title of the song
- `artist`: who performed it
- `genre`: the type of music

The class also tracks information about every song created:

| Class attribute | What it stores |
| --- | --- |
| `count` | The total number of songs created |
| `genres` | A list of all unique genres |
| `artists` | A list of all unique artists |
| `genre_count` | The number of songs in each genre, e.g. `{"Rap": 5, "Rock": 1}` |
| `artists_count` | The number of songs by each artist, e.g. `{"Beyonce": 17, "Jay-Z": 40}` |

## Class methods

These run automatically whenever a new song is created:

- `add_song_to_count()`: increases `count` by one.
- `add_to_genres(genre)`: adds a new genre to `genres`, with no duplicates.
- `add_to_artists(artist)`: adds a new artist to `artists`, with no duplicates.
- `add_to_genre_count(genre)`: increases the number of songs for that genre, or starts it at 1.
- `add_to_artists_count(artist)`: increases the number of songs for that artist, or starts it at 1.

## Example

```python
from lib.song import Song

song1 = Song("99 Problems", "Jay-Z", "Rap")
song2 = Song("Halo", "Beyonce", "Pop")

print(Song.count)         # 2
print(Song.genres)        # ['Rap', 'Pop']
print(Song.artists)       # ['Jay-Z', 'Beyonce']
print(Song.genre_count)   # {'Rap': 1, 'Pop': 1}
print(Song.artists_count) # {'Jay-Z': 1, 'Beyonce': 1}
```

## Getting started

1. Clone the repository:

   ```
   git clone https://github.com/petermboya/python-music-library-system-lab.git
   cd python-music-library-system-lab
   ```

2. Create and activate a virtual environment, then install the test tools:

   ```
   python3 -m venv .venv
   source .venv/bin/activate
   pip install pytest
   ```

3. Run the tests:

   ```
   pytest -x
   ```

## Test results

![Dark terminal showing a pytest failure in TestSong.test_has_artist_count. The test asserts that Song.artist_count for Jay Z equals 1, but raises KeyError: Jay Z at lib/testing/song_test.py:49. The summary reads 1 failed, 5 passed in 0.20s and stopping after 1 failures. The command-line prompt is visible below the output.](screenshot.png)

## Project structure

```
.
├── lib/
│   ├── song.py        # The Song class
│   └── testing/       # Tests for the Song class
├── README.md
└── screenshot.png
```