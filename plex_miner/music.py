from typing import Iterable
from plexapi.server import PlexServer
from .client import find_section


def _track_record(track) -> dict:
    media_files = []
    for media in track.media or []:
        for part in media.parts or []:
            media_files.append(
                {
                    "file": part.file,
                    "size_bytes": part.size,
                    "container": media.container,
                    "audio_codec": media.audioCodec,
                    "bitrate_kbps": media.bitrate,
                    "duration_ms": media.duration,
                }
            )
    return {
        "title": track.title,
        "track_number": track.index,
        "disc_number": track.parentIndex,
        "duration_ms": track.duration,
        "rating": track.userRating,
        "view_count": track.viewCount,
        "last_viewed_at": (
            track.lastViewedAt.isoformat() if track.lastViewedAt else None
        ),
        "media": media_files,
    }


def _album_record(album) -> dict:
    return {
        "title": album.title,
        "year": album.year,
        "rating": album.rating,
        "user_rating": album.userRating,
        "studio": album.studio,
        "summary": album.summary,
        "originally_available_at": (
            album.originallyAvailableAt.isoformat()
            if album.originallyAvailableAt
            else None
        ),
        "added_at": album.addedAt.isoformat() if album.addedAt else None,
        "genres": [g.tag for g in album.genres or []],
        "tracks": [_track_record(t) for t in album.tracks()],
    }


def _artist_record(artist, include_tracks: bool = True) -> dict:
    record = {
        "name": artist.title,
        "summary": artist.summary,
        "country": [c.tag for c in artist.countries or []],
        "genres": [g.tag for g in artist.genres or []],
        "styles": [s.tag for s in artist.styles or []],
        "moods": [m.tag for m in artist.moods or []],
        "added_at": artist.addedAt.isoformat() if artist.addedAt else None,
        "albums": [],
    }
    for album in artist.albums():
        if include_tracks:
            record["albums"].append(_album_record(album))
        else:
            record["albums"].append(
                {
                    "title": album.title,
                    "year": album.year,
                    "track_count": len(album.tracks()),
                }
            )
    return record


def extract_music(
    server: PlexServer,
    section_name: str | None = None,
    include_tracks: bool = True,
) -> list[dict]:
    section = find_section(server, "artist", section_name)
    return [_artist_record(a, include_tracks) for a in section.all()]


def iter_artists(
    server: PlexServer,
    section_name: str | None = None,
    include_tracks: bool = True,
) -> Iterable[dict]:
    section = find_section(server, "artist", section_name)
    for artist in section.all():
        yield _artist_record(artist, include_tracks)
