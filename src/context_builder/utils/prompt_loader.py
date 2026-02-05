from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import frontmatter
from jinja2 import Environment, FileSystemLoader, StrictUndefined


@dataclass
class LoadedPrompt:
    config: dict[str, Any]
    messages: list[dict[str, str]]


def _get_prompts_dir() -> Path:
    # Resolve prompts directory relative to repository root.
    # This file lives at src/context_builder/utils/prompt_loader.py
    repo_root = Path(__file__).resolve().parents[3]
    return repo_root / "prompts"


def _parse_messages(rendered: str) -> list[dict[str, str]]:
    messages: list[dict[str, str]] = []
    current_role: str | None = None
    current_lines: list[str] = []

    def flush() -> None:
        nonlocal current_role, current_lines
        if current_role is None:
            return
        content = "\n".join(current_lines).strip()
        if content:
            messages.append({"role": current_role, "content": content})
        current_role = None
        current_lines = []

    for line in rendered.splitlines():
        if line.endswith(":") and line[:-1] in {"system", "user", "assistant"}:
            flush()
            current_role = line[:-1]
            continue
        current_lines.append(line)

    flush()
    if not messages:
        raise ValueError("Prompt must define at least one role section.")
    return messages


def load_prompt(prompt_name: str, **kwargs: Any) -> LoadedPrompt:
    """
    Load a Markdown prompt by name, render via Jinja, and return config + messages.

    prompt_name can be a relative path like:
    - "extractors/tier1_content_extraction"
    - "strategists/linkedin_strategist"
    - "creators/linkedin/contrarian"
    """
    prompts_dir = _get_prompts_dir()
    prompt_path = (prompts_dir / f"{prompt_name}.md").resolve()
    if not prompt_path.exists():
        raise FileNotFoundError(f"Prompt not found: {prompt_path}")

    # Load frontmatter
    post = frontmatter.load(prompt_path)
    config = dict(post.metadata)

    # Render body with Jinja (includes allowed)
    env = Environment(
        loader=FileSystemLoader(str(prompts_dir)),
        undefined=StrictUndefined,
        autoescape=False,
        keep_trailing_newline=True,
    )
    template = env.from_string(post.content)
    rendered = template.render(**kwargs)

    messages = _parse_messages(rendered)
    return LoadedPrompt(config=config, messages=messages)
