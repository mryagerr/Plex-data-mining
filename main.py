import argparse
import json
import os
import sys
from pathlib import Path

from plex_miner import connect, extract_movies, extract_music


def _write_output(data, path: Path | None) -> None:
    payload = json.dumps(data, indent=2, ensure_ascii=False, default=str)
    if path:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(payload, encoding="utf-8")
        print(f"Wrote {path} ({len(data)} items)")
    else:
        print(payload)


def cmd_movies(args) -> int:
    server = connect()
    section = args.section or os.getenv("PLEX_MOVIE_SECTION") or None
    movies = extract_movies(server, section_name=section)
    _write_output(movies, Path(args.output) if args.output else None)
    return 0


def cmd_music(args) -> int:
    server = connect()
    section = args.section or os.getenv("PLEX_MUSIC_SECTION") or None
    artists = extract_music(
        server, section_name=section, include_tracks=not args.no_tracks
    )
    _write_output(artists, Path(args.output) if args.output else None)
    return 0


def cmd_all(args) -> int:
    server = connect()
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    movie_section = os.getenv("PLEX_MOVIE_SECTION") or None
    music_section = os.getenv("PLEX_MUSIC_SECTION") or None

    movies = extract_movies(server, section_name=movie_section)
    _write_output(movies, out_dir / "movies.json")

    artists = extract_music(
        server, section_name=music_section, include_tracks=not args.no_tracks
    )
    _write_output(artists, out_dir / "music.json")
    return 0


def cmd_sections(_args) -> int:
    server = connect()
    for section in server.library.sections():
        print(f"{section.key}\t{section.type}\t{section.title}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Mine data from a local Plex server.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_movies = sub.add_parser("movies", help="Extract all movies")
    p_movies.add_argument("--section", help="Plex movie library name")
    p_movies.add_argument("-o", "--output", help="Output JSON file (defaults to stdout)")
    p_movies.set_defaults(func=cmd_movies)

    p_music = sub.add_parser("music", help="Extract all music (artists/albums/tracks)")
    p_music.add_argument("--section", help="Plex music library name")
    p_music.add_argument(
        "--no-tracks",
        action="store_true",
        help="Skip per-track detail (faster, smaller output)",
    )
    p_music.add_argument("-o", "--output", help="Output JSON file (defaults to stdout)")
    p_music.set_defaults(func=cmd_music)

    p_all = sub.add_parser("all", help="Extract movies and music to a directory")
    p_all.add_argument(
        "-d", "--output-dir", default="output", help="Output directory (default: output)"
    )
    p_all.add_argument(
        "--no-tracks", action="store_true", help="Skip per-track detail for music"
    )
    p_all.set_defaults(func=cmd_all)

    p_sections = sub.add_parser("sections", help="List Plex library sections")
    p_sections.set_defaults(func=cmd_sections)

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
