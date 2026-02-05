from __future__ import annotations

import hashlib
import secrets
from datetime import datetime, timezone


def source_id_from_text(text: str) -> str:
    digest = hashlib.sha1(text.encode("utf-8")).hexdigest()
    return digest


def source_id_from_url(url: str) -> str:
    return source_id_from_text(url)


def batch_id() -> str:
    ts = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
    rand = secrets.token_hex(4)
    return f"{ts}-{rand}"
