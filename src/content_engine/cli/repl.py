from __future__ import annotations

import shlex
from cmd import Cmd
from pathlib import Path

from content_engine.pipeline import ContentEnginePipeline, PipelineError


class ContentEngineRepl(Cmd):
    intro = "Content Engine V3 (v0). Type /help for commands."
    prompt = "engine> "

    def default(self, line: str) -> None:
        if line.startswith("/"):
            cmd, *rest = shlex.split(line[1:])
            method = getattr(self, f"do_{cmd}", None)
            if method:
                method(" ".join(rest))
                return
        print("Unknown command. Type /help.")

    def do_help(self, _arg: str) -> None:
        print("Commands:")
        print("  /run <youtube_url> --platform linkedin")
        print("  /run --text <path> --platform linkedin")
        print("  /run --pdf <path> --platform linkedin")
        print("  /status <batch_id>")
        print("  /help")
        print("  /exit")

    def do_exit(self, _arg: str) -> bool:
        print("Bye.")
        return True

    def do_status(self, arg: str) -> None:
        if not arg:
            print("Usage: /status <batch_id>")
            return
        from content_engine.utils.paths import logs_dir
        path = logs_dir() / f"{arg}.jsonl"
        if not path.exists():
            print(f"No log found for batch {arg}.")
            return
        lines = path.read_text(encoding="utf-8").strip().splitlines()
        if not lines:
            print(f"No events for batch {arg}.")
            return
        last = lines[-1]
        print(last)

    def do_run(self, arg: str) -> None:
        args = shlex.split(arg)
        if not args:
            print("Usage: /run <youtube_url> --platform linkedin")
            return

        parsed = parse_run_args(args)
        platform = parsed["platform"]
        text_path = parsed["text_path"]
        pdf_path = parsed["pdf_path"]
        url = parsed["url"]

        pipeline = ContentEnginePipeline()
        try:
            if text_path:
                batch = pipeline.run_text_file(Path(text_path), platform=platform)
            elif pdf_path:
                batch = pipeline.run_pdf_file(Path(pdf_path), platform=platform)
            elif url:
                batch = pipeline.run_youtube(url, platform=platform)
            else:
                print("Usage: /run <youtube_url> --platform linkedin")
                return
            print(f"Run complete. Batch: {batch}")
        except PipelineError as exc:
            print(f"Pipeline error: {exc}")
        except Exception as exc:
            print(f"Unexpected error: {exc}")


def run_repl() -> None:
    ContentEngineRepl().cmdloop()


def parse_run_args(args: list[str]) -> dict[str, str | None]:
    platform = "linkedin"
    text_path = None
    pdf_path = None
    url = None

    i = 0
    while i < len(args):
        token = args[i]
        if token == "--platform" and i + 1 < len(args):
            platform = args[i + 1]
            i += 2
            continue
        if token == "--text" and i + 1 < len(args):
            text_path = args[i + 1]
            i += 2
            continue
        if token == "--pdf" and i + 1 < len(args):
            pdf_path = args[i + 1]
            i += 2
            continue
        if not token.startswith("--") and url is None:
            url = token
            i += 1
            continue
        i += 1

    return {"platform": platform, "text_path": text_path, "pdf_path": pdf_path, "url": url}
