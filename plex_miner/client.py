import os
from plexapi.server import PlexServer
from dotenv import load_dotenv

load_dotenv()


def connect(baseurl: str | None = None, token: str | None = None) -> PlexServer:
    baseurl = baseurl or os.getenv("PLEX_BASEURL", "http://localhost:32400")
    token = token or os.getenv("PLEX_TOKEN")
    if not token:
        raise RuntimeError(
            "PLEX_TOKEN is required. Set it in .env or pass token explicitly."
        )
    return PlexServer(baseurl, token)


def find_section(server: PlexServer, section_type: str, name: str | None = None):
    if name:
        return server.library.section(name)
    for section in server.library.sections():
        if section.type == section_type:
            return section
    raise LookupError(f"No library section of type '{section_type}' found")
