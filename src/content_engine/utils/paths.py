from __future__ import annotations

from pathlib import Path


def repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def data_dir() -> Path:
    return repo_root() / "data"


def logs_dir() -> Path:
    return repo_root() / "logs"


def prompt_dir() -> Path:
    return repo_root() / "prompts"
