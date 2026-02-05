from __future__ import annotations

import os
from typing import Any

import requests


DEFAULT_RAPIDAPI_HOST = "youtube-transcripts.p.rapidapi.com"
TRANSCRIPT_ENDPOINT = f"https://{DEFAULT_RAPIDAPI_HOST}/youtube/transcript"


class TranscriptFetchError(RuntimeError):
    pass


def fetch_transcript(url: str, rapidapi_key: str, rapidapi_host: str | None = None) -> dict[str, Any]:
    host = rapidapi_host or os.getenv("RAPIDAPI_HOST", DEFAULT_RAPIDAPI_HOST)
    endpoint = f"https://{host}/youtube/transcript"
    headers = {
        "x-rapidapi-host": host,
        "x-rapidapi-key": rapidapi_key,
    }
    resp = requests.get(endpoint, headers=headers, params={"url": url}, timeout=60)
    if resp.status_code != 200:
        raise TranscriptFetchError(f"RapidAPI transcript fetch failed: {resp.status_code} {resp.text}")
    return resp.json()
