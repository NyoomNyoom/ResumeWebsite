"""Build the site into dist/ from templates/, static/ and site.toml.

Usage:
    python build.py            build, and list everything still to fill in
    python build.py --strict   the same, but exit 1 if anything is missing
"""

import argparse
import datetime
import shutil
import sys
import tomllib
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from markupsafe import Markup

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
PAGES = ["index", "projects", "redesigns", "about", "contact"]


class Gaps:
    """Collects the settings that are blank, and marks them on the page."""

    def __init__(self) -> None:
        self.found: dict[str, None] = {}  # a dict keeps the order

    def note(self, label: str) -> str:
        """Record a missing item without printing anything."""
        self.found[label] = None
        return ""

    def fill(self, value: str, placeholder: str, label: str) -> str | Markup:
        """Return the value, or a marked [placeholder] if it is blank."""
        if value:
            return value
        self.note(label)
        return Markup('<span class="ph">[{}]</span>').format(placeholder)


def check_files(config: dict) -> None:
    """Stop if site.toml names a file that is not in static/."""
    names = [config["resume"]["pdf"], *config["images"].values()]
    absent = [n for n in names if n and not (ROOT / "static" / n).is_file()]
    if absent:
        sys.exit(f"Not found in static/: {', '.join(absent)}")


def build() -> list[str]:
    config = tomllib.loads((ROOT / "site.toml").read_text(encoding="utf-8"))
    check_files(config)

    gaps = Gaps()
    env = Environment(
        loader=FileSystemLoader(ROOT / "templates"),
        autoescape=True,
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
    )
    env.globals.update(
        config,
        fill=gaps.fill,
        note=gaps.note,
        year=datetime.date.today().year,
    )

    shutil.rmtree(DIST, ignore_errors=True)
    shutil.copytree(ROOT / "static", DIST, ignore=shutil.ignore_patterns(".gitkeep"))
    for page in PAGES:
        html = env.get_template(f"{page}.html").render(page=page)
        (DIST / f"{page}.html").write_text(html, encoding="utf-8")
    return list(gaps.found)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the site into dist/.")
    parser.add_argument("--strict", action="store_true", help="fail if anything is still missing")
    args = parser.parse_args()

    missing = build()
    print(f"Built {len(PAGES)} pages into {DIST}")
    if missing:
        print(f"\nStill to fill in ({len(missing)}):")
        print("\n".join(f"  - {item}" for item in missing))
        if args.strict:
            sys.exit(1)


if __name__ == "__main__":
    main()
