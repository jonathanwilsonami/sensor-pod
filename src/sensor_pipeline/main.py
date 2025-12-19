from __future__ import annotations

from datetime import datetime
from pathlib import Path
import os
import re
import yaml

TOKEN_RE = re.compile(r"\{date:([^{}]+)\}")

def render(s: str) -> str:
    # Replace {date:%Y-%m-%d} with today's date formatted
    def repl(m: re.Match[str]) -> str:
        fmt = m.group(1)
        return datetime.now().strftime(fmt)
    return TOKEN_RE.sub(repl, s)

def run_pipeline(config_path: Path) -> None:
    cfg = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    pipeline = cfg.get("pipeline", {})
    name = pipeline.get("name", "pipeline")
    steps = pipeline.get("steps", [])

    print(f"== Running pipeline: {name} ==")

    for i, step in enumerate(steps, start=1):
        op = step.get("op")
        params = step.get("params", {}) or {}

        if op == "print":
            msg = str(params.get("message", ""))
            print(f"[step {i}] {render(msg)}")
        else:
            raise ValueError(f"Unknown op: {op}")

    print("== Done ==")

def main() -> None:
    config_file = os.environ.get("PIPELINE_CONFIG", "/app/config/pipeline.yaml")
    run_pipeline(Path(config_file))