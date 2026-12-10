"""Read the video list of a YouTube playlist without the YouTube Data API.

The public playlist page holds the list of videos in its page data. This module
reads that page and returns the video IDs and the titles. If the page cannot be
read, or the page layout changes, the caller gets an empty list and the site
still works.
"""
import json
import re
import urllib.request

PAGE_URL = "https://www.youtube.com/playlist?list={}"
TIMEOUT_SECONDS = 10
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
)
INITIAL_DATA_RE = re.compile(r"var ytInitialData = (\{.*?\});</script>", re.S)
VIDEO_ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")

MAX_VIDEOS = 200


def _read_page(playlist_id):
    request = urllib.request.Request(
        PAGE_URL.format(playlist_id),
        headers={"User-Agent": USER_AGENT, "Accept-Language": "en"},
    )
    with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
        return response.read().decode("utf-8", "replace")


def _new_lockups(node, out):
    """Collect the current YouTube page blocks that hold one video each."""
    if isinstance(node, dict):
        lockup = node.get("lockupViewModel")
        if isinstance(lockup, dict):
            out.append(lockup)
        for value in node.values():
            _new_lockups(value, out)
    elif isinstance(node, list):
        for value in node:
            _new_lockups(value, out)


def _new_title(lockup):
    metadata = lockup.get("metadata") or {}
    title = (metadata.get("lockupMetadataViewModel") or {}).get("title") or {}
    text = title.get("content") or title.get("simpleText") or ""
    return str(text).strip()


def _new_video_id(lockup):
    video_id = (lockup.get("contentId") or "").strip()
    if lockup.get("contentType") not in (None, "LOCKUP_CONTENT_TYPE_VIDEO"):
        return ""
    return video_id


def _old_renderers(node, out):
    """Collect the older playlist rows, used when the page still has them."""
    if isinstance(node, dict):
        renderer = node.get("playlistVideoRenderer")
        if isinstance(renderer, dict):
            out.append(renderer)
        for value in node.values():
            _old_renderers(value, out)
    elif isinstance(node, list):
        for value in node:
            _old_renderers(value, out)


def _old_title(renderer):
    title = renderer.get("title") or {}
    if isinstance(title.get("simpleText"), str):
        return title["simpleText"].strip()
    runs = title.get("runs") or []
    return "".join(part.get("text", "") for part in runs).strip()


def fetch_playlist_items(playlist_id):
    """Return a list of {"video_id", "title"} in playlist order.

    An empty list means the page could not be read. No exception is raised.
    """
    playlist_id = (playlist_id or "").strip()
    if not playlist_id:
        return []

    try:
        html = _read_page(playlist_id)
    except Exception:
        return []

    match = INITIAL_DATA_RE.search(html)
    if not match:
        return []
    try:
        data = json.loads(match.group(1))
    except ValueError:
        return []

    pairs = []
    lockups = []
    _new_lockups(data, lockups)
    for lockup in lockups:
        video_id = _new_video_id(lockup)
        if video_id:
            pairs.append((video_id, _new_title(lockup)))

    if not pairs:
        renderers = []
        _old_renderers(data, renderers)
        for renderer in renderers:
            video_id = (renderer.get("videoId") or "").strip()
            if video_id:
                pairs.append((video_id, _old_title(renderer)))

    items = []
    seen = set()
    for video_id, title in pairs:
        if not VIDEO_ID_RE.match(video_id) or video_id in seen:
            continue
        seen.add(video_id)
        items.append({"video_id": video_id, "title": title or "Untitled video"})
        if len(items) >= MAX_VIDEOS:
            break
    return items
