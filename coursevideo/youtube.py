"""Read YouTube links without the YouTube Data API.

The module pulls the video ID and the playlist ID out of a normal YouTube
address, and builds the free thumbnail address for a video.
"""
import re
from urllib.parse import parse_qs, urlparse

VIDEO_HOSTS = {
    "youtube.com",
    "www.youtube.com",
    "m.youtube.com",
    "music.youtube.com",
    "youtube-nocookie.com",
    "www.youtube-nocookie.com",
}
SHORT_HOSTS = {"youtu.be", "www.youtu.be"}

VIDEO_ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")
PLAYLIST_ID_RE = re.compile(r"^[A-Za-z0-9_-]{10,60}$")

VIDEO_PATH_PREFIXES = ("embed", "shorts", "live", "v")


def _clean(value):
    return (value or "").strip()


def extract_video_id(url):
    """Return the 11 character video ID, or an empty string."""
    url = _clean(url)
    if not url:
        return ""
    parsed = urlparse(url if "://" in url else f"https://{url}")
    host = (parsed.netloc or "").lower().split(":")[0]
    path_parts = [part for part in parsed.path.split("/") if part]
    query = parse_qs(parsed.query)

    if host in SHORT_HOSTS:
        candidate = path_parts[0] if path_parts else ""
        return candidate if VIDEO_ID_RE.match(candidate) else ""

    if host not in VIDEO_HOSTS:
        return ""

    if path_parts and path_parts[0] == "watch":
        candidate = query.get("v", [""])[0]
        return candidate if VIDEO_ID_RE.match(candidate) else ""

    if len(path_parts) >= 2 and path_parts[0] in VIDEO_PATH_PREFIXES:
        candidate = path_parts[1]
        return candidate if VIDEO_ID_RE.match(candidate) else ""

    return ""


def extract_playlist_id(url):
    """Return the playlist ID, or an empty string."""
    url = _clean(url)
    if not url:
        return ""
    parsed = urlparse(url if "://" in url else f"https://{url}")
    host = (parsed.netloc or "").lower().split(":")[0]
    if host not in VIDEO_HOSTS:
        return ""
    query = parse_qs(parsed.query)
    candidate = query.get("list", [""])[0]
    if not candidate and parsed.path.rstrip("/").endswith("/playlist"):
        candidate = ""
    return candidate if PLAYLIST_ID_RE.match(candidate) else ""


def video_thumbnail(video_id):
    return f"https://img.youtube.com/vi/{video_id}/hqdefault.jpg" if video_id else ""


def read_link(url, content_type):
    """Return (video_id, playlist_id, thumbnail_url, error message).

    No network call is made. A playlist address that also holds a video ID
    gives a real thumbnail. A playlist without one gets an empty thumbnail,
    and the page shows the built-in fallback picture.
    """
    url = _clean(url)
    if not url:
        return "", "", "", "Paste a YouTube link."

    parsed = urlparse(url if "://" in url else f"https://{url}")
    host = (parsed.netloc or "").lower().split(":")[0]
    if host not in VIDEO_HOSTS and host not in SHORT_HOSTS:
        return "", "", "", "This is not a YouTube link. Use a youtube.com or youtu.be address."

    video_id = extract_video_id(url)
    playlist_id = extract_playlist_id(url)

    if content_type == "playlist":
        if not playlist_id:
            return (
                "",
                "",
                "",
                "No playlist ID in this link. Copy the address from the playlist page. "
                "It must contain list=…",
            )
        thumbnail = video_thumbnail(video_id)
        return video_id, playlist_id, thumbnail, ""

    if not video_id:
        return "", "", "", "No video ID in this link. Use a normal watch, share or shorts link."
    return video_id, "", video_thumbnail(video_id), ""
