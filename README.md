# Plex Data Mining

Pull movie and music library data from a local Plex Media Server using
[`plexapi`](https://github.com/pkkid/python-plexapi).

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# edit .env and set PLEX_TOKEN
```

To find your Plex token, see the
[official guide](https://support.plex.tv/articles/204059436-finding-an-authentication-token-x-plex-token/).

## Usage

```bash
# List library sections (useful to find your section names)
python main.py sections

# Dump movies to JSON
python main.py movies -o output/movies.json

# Dump music (artists -> albums -> tracks)
python main.py music -o output/music.json

# Skip per-track detail (faster)
python main.py music --no-tracks -o output/music.json

# Dump everything in one go
python main.py all -d output
```

Each command writes JSON to the given path or to stdout if no `-o` is provided.

## Library use

```python
from plex_miner import connect, extract_movies, extract_music

server = connect()
movies = extract_movies(server)
artists = extract_music(server, include_tracks=False)
```

## Fields

**Movies:** title, year, ratings, studio, tagline, summary, duration, release/added
dates, view stats, genres, directors, writers, actors, countries, GUID, and per-file
media details (codec, resolution, bitrate, size, path).

**Music:** artist (name, summary, country, genres, styles, moods) → albums (title,
year, ratings, summary, genres) → tracks (title, disc/track number, duration,
ratings, view stats, media file details).
