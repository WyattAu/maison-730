"""The estate.data envelope, in one place (docs/32 #333).

Every persisted JSON file is an envelope -- {"fmt": "estate.data", "ver":
1, "kind": ..., "updated_at": ..., "data": {...}} -- and loaders reject a
file of another kind or a newer version. Four modules had their own copy
of that check; this is the one implementation.

The estate rule: atomic writes (tmp + rename), deterministic serialization
(sorted keys), and corrupt state fails loud, never silently.
"""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
from typing import Any

FMT = "estate.data"
VER = 1


def envelope(kind: str, data: Any, updated_at: str | None = None) -> dict:
    return {
        "fmt": FMT,
        "ver": VER,
        "kind": kind,
        "updated_at": updated_at or dt.datetime.now(dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "data": data,
    }


def load(path: str | Path, kind: str) -> Any:
    """The `data` payload of a file of exactly this kind, or ValueError."""
    raw = json.loads(Path(path).read_text())
    if raw.get("fmt") != FMT or raw.get("kind") != kind:
        raise ValueError(f"not a {kind} {FMT} file: {path}")
    ver = raw.get("ver", VER)
    if not isinstance(ver, int) or ver > VER:
        raise ValueError(f"{path}: envelope version {ver} is newer than this reader ({VER})")
    return raw["data"]


def save(path: str | Path, kind: str, data: Any) -> Path:
    """Atomic, deterministic write of an envelope."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(json.dumps(envelope(kind, data), indent=2, sort_keys=True) + "\n")
    tmp.replace(p)
    return p
