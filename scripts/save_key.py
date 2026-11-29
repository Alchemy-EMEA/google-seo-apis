#!/usr/bin/env python3
"""Save one API key to this folder's .env file, typed at a hidden prompt.

Run it yourself, in your own terminal window (not through your coding agent), so the key never appears on screen,
in your shell history or in the agent's chat:

    python3 scripts/save_key.py CRUX_API_KEY

The key is written to .env (git-ignored, readable only by you) and never printed. Python 3.10+, standard library.
"""

from __future__ import annotations

import argparse
import getpass
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALLOWED = ("CRUX_API_KEY", "PSI_API_KEY", "GOOGLE_API_KEY", "YOUTUBE_API_KEY", "KG_API_KEY")
KEY_SHAPE = re.compile(r"^[A-Za-z0-9_\-]{30,60}$")  # Google API keys are 39 characters today


def upsert(text: str, name: str, value: str) -> str:
    """Replace NAME=... in a .env file's text, or append it."""
    lines = text.splitlines()
    pattern = re.compile(rf"^\s*(export\s+)?{re.escape(name)}\s*=")
    for i, line in enumerate(lines):
        if pattern.match(line):
            lines[i] = f"{name}={value}"
            break
    else:
        lines.append(f"{name}={value}")
    return "\n".join(lines) + "\n"


def gitignored(root: Path) -> bool:
    gi = root / ".gitignore"
    return gi.is_file() and any(line.strip() in (".env", "/.env", ".env*") for line in gi.read_text().splitlines())


def save(name: str, value: str, env_path: Path) -> None:
    text = env_path.read_text(encoding="utf-8") if env_path.exists() else ""
    # Create the file as owner-only from the start, so it is never briefly readable by others.
    fd = os.open(env_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    try:
        os.chmod(env_path, 0o600)  # also tighten an existing .env
    except OSError:
        pass
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(upsert(text, name, value))


def main(argv: list[str] | None = None, prompt=getpass.getpass) -> int:
    parser = argparse.ArgumentParser(description="Save an API key to .env from a hidden prompt.")
    parser.add_argument("name", choices=ALLOWED, help="which variable to set")
    parser.add_argument("--env-file", default=str(ROOT / ".env"))
    args = parser.parse_args(argv)

    env_path = Path(args.env_file)
    if not gitignored(env_path.parent):
        print(f"Stopping: {env_path.parent / '.gitignore'} doesn't list .env, so the key could be committed.")
        return 1
    value = prompt(f"Paste {args.name} and press Enter (nothing will show): ").strip()
    if not value:
        print("Nothing entered. Nothing saved.")
        return 1
    if not KEY_SHAPE.match(value):
        print("That doesn't look like a Google API key (they are about 39 letters, digits, - and _). Nothing saved.")
        return 1
    save(args.name, value, env_path)
    print(f"Saved {args.name} to {env_path.name} (not shown). Next: python3 scripts/check_keys.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
