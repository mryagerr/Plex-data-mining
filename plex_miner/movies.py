from typing import Iterable
from plexapi.server import PlexServer
from .client import find_section


def _media_info(movie) -> list[dict]:
    info = []
    for media in movie.media or []:
        for part in media.parts or []:
            info.append(
                {
                    "file": part.file,
                    "size_bytes": part.size,
                    "container": media.container,
                    "video_codec": media.videoCodec,
                    "audio_codec": media.audioCodec,
                    "video_resolution": media.videoResolution,
                    "width": media.width,
                    "height": media.height,
                    "bitrate_kbps": media.bitrate,
                    "duration_ms": media.duration,
                }
            )
    return info


def _movie_record(movie) -> dict:
    return {
        "title": movie.title,
        "year": movie.year,
        "rating": movie.rating,
        "audience_rating": movie.audienceRating,
        "content_rating": movie.contentRating,
        "studio": movie.studio,
        "tagline": movie.tagline,
        "summary": movie.summary,
        "duration_ms": movie.duration,
        "originally_available_at": (
            movie.originallyAvailableAt.isoformat()
            if movie.originallyAvailableAt
            else None
        ),
        "added_at": movie.addedAt.isoformat() if movie.addedAt else None,
        "view_count": movie.viewCount,
        "last_viewed_at": (
            movie.lastViewedAt.isoformat() if movie.lastViewedAt else None
        ),
        "genres": [g.tag for g in movie.genres or []],
        "directors": [d.tag for d in movie.directors or []],
        "writers": [w.tag for w in movie.writers or []],
        "actors": [a.tag for a in movie.roles or []],
        "countries": [c.tag for c in movie.countries or []],
        "media": _media_info(movie),
        "guid": movie.guid,
    }


def extract_movies(
    server: PlexServer, section_name: str | None = None
) -> list[dict]:
    section = find_section(server, "movie", section_name)
    return [_movie_record(m) for m in section.all()]


def iter_movies(
    server: PlexServer, section_name: str | None = None
) -> Iterable[dict]:
    section = find_section(server, "movie", section_name)
    for movie in section.all():
        yield _movie_record(movie)
