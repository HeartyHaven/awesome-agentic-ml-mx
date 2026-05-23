#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from pathlib import Path
from urllib.parse import urlparse


REQUIRED = {"name", "url", "category", "type", "language", "why"}


def valid_url(url: str) -> bool:
    parsed = urlparse(url)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    data_path = root / "data" / "projects.json"
    projects = json.loads(data_path.read_text(encoding="utf-8"))

    errors: list[str] = []
    seen_names: set[str] = set()
    seen_urls: set[str] = set()

    if not isinstance(projects, list):
        errors.append("projects.json must contain a list")
    else:
        for index, project in enumerate(projects):
            missing = REQUIRED - set(project)
            if missing:
                errors.append(f"item {index} missing fields: {', '.join(sorted(missing))}")
                continue

            name = str(project["name"]).strip()
            url = str(project["url"]).strip()
            why = str(project["why"]).strip()

            if not name:
                errors.append(f"item {index} has empty name")
            if name.lower() in seen_names:
                errors.append(f"duplicate name: {name}")
            seen_names.add(name.lower())

            if not valid_url(url):
                errors.append(f"{name} has invalid URL: {url}")
            if url in seen_urls:
                errors.append(f"duplicate URL: {url}")
            seen_urls.add(url)

            if len(why.split()) < 6:
                errors.append(f"{name} has a vague 'why' field")
            if why.endswith("!"):
                errors.append(f"{name} uses promotional punctuation")

    if errors:
        print("Project validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Validated {len(projects)} projects.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

