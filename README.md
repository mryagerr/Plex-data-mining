# Plex Data Mining

Export your Plex movie and music library to JSON using [`plexapi`](https://github.com/pkkid/python-plexapi). Run it once to get a full snapshot, or re-run anytime to refresh.

---

## Requirements

- Python 3.9+
- A running Plex Media Server (local or remote)
- Your [Plex authentication token](https://support.plex.tv/articles/204059436-finding-an-authentication-token-x-plex-token/)

---

## Quick Start

```bash
# 1. Clone and enter the project
git clone https://github.com/mryagerr/plex-data-mining.git
cd plex-data-mining

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up your config
cp .env.example .env
```

Open `.env` and fill in your details:

```env
PLEX_BASEURL=http://localhost:32400   # URL of your Plex server
PLEX_TOKEN=your-plex-token-here       # Required — see link above
PLEX_MOVIE_SECTION=                   # Optional: name of your movie library
PLEX_MUSIC_SECTION=                   # Optional: name of your music library
```

---

## Usage

### Not sure what your library sections are named?

```bash
python main.py sections
```

This lists every library section on your server (ID, type, and name).

---

### Export movies

```bash
# Save to a file
python main.py movies -o output/movies.json

# Target a specific library by name
python main.py movies --section "My Movies" -o output/movies.json

# Print to stdout instead
python main.py movies
```

---

### Export music

```bash
# Save artists → albums → tracks to a file
python main.py music -o output/music.json

# Skip per-track details (faster, smaller output)
python main.py music --no-tracks -o output/music.json

# Target a specific library by name
python main.py music --section "Jazz" -o output/jazz.json
```

---

### Export everything at once

```bash
# Writes output/movies.json and output/music.json
python main.py all -d output

# Skip track details for music
python main.py all -d output --no-tracks
```

---

## Output Format

All output is UTF-8 JSON. If no output path is given, results print to stdout.

### Movies (`movies.json`)

Each item is a flat object:

| Field | Description |
|---|---|
| `title`, `year` | Title and release year |
| `rating`, `audience_rating` | Critic and audience scores |
| `studio`, `tagline`, `summary` | Descriptive metadata |
| `duration_ms` | Runtime in milliseconds |
| `originally_available_at` | Original release date |
| `added_at`, `last_viewed_at` | Plex timestamps |
| `view_count` | Times played |
| `genres`, `directors`, `writers`, `actors`, `countries` | Lists of strings |
| `guid` | Plex unique identifier |
| `media` | List of file records (see below) |

Each `media` file record includes: `container`, `video_codec`, `audio_codec`, `resolution`, `bitrate`, `size_bytes`, `file`.

### Music (`music.json`)

Hierarchical structure: **artist → albums → tracks**

**Artist fields:** `name`, `summary`, `country`, `genres`, `styles`, `moods`, `added_at`

**Album fields:** `title`, `year`, `rating`, `audience_rating`, `studio`, `summary`, `genres`

**Track fields:** `title`, `track_number`, `disc_number`, `duration_ms`, `rating`, `audience_rating`, `view_count`, `media`

Tracks are omitted when `--no-tracks` is used.

---

## Using as a Library

```python
from plex_miner import connect, extract_movies, extract_music

server = connect()

# All movies as a list of dicts
movies = extract_movies(server)

# Music without per-track detail (faster)
artists = extract_music(server, include_tracks=False)

# Target a specific section
movies = extract_movies(server, section_name="Home Videos")
```

Memory-efficient generators are also available:

```python
from plex_miner.movies import iter_movies
from plex_miner.music import iter_artists

for movie in iter_movies(server):
    print(movie["title"])

for artist in iter_artists(server, include_tracks=True):
    print(artist["name"])
```
