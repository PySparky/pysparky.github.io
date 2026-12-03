#!/usr/bin/env python3
"""Validate the static routes and generated package API artifacts."""

from __future__ import annotations

import json
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
MANIFEST = ROOT / "public" / "api-sources.json"
LEGACY_ROUTES = (
    "/",
    "/learn/",
    "/learn/examples/",
    "/learn/getting-started/",
    "/learn/style-guide/",
    "/learn/testing-performance/",
    "/handbook/",
    "/cookbook/",
    "/libraries/",
    "/contribute/",
    "/about/licensing/",
    "/about/third-party-notices/",
)


def require_file(path: Path, *, description: str, nonempty: bool = True) -> bytes:
    if not path.is_file():
        raise ValueError(f"missing {description}: {path.relative_to(DIST)}")
    content = path.read_bytes()
    if nonempty and not content.strip():
        raise ValueError(f"empty {description}: {path.relative_to(DIST)}")
    return content


def validate_routes() -> None:
    for route in LEGACY_ROUTES:
        relative = route.lstrip("/")
        page = DIST / (Path(relative) / "index.html" if relative else "index.html")
        require_file(page, description=f"legacy page route {route}")
        print(f"route ok: {route}")

    require_file(
        DIST / "assets" / "javascripts" / "LICENSE",
        description="legacy JavaScript license URL",
    )


def validate_api_sources() -> None:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    packages = manifest.get("packages")
    if not isinstance(packages, list) or not packages:
        raise ValueError("API source manifest has no packages")

    api_index = require_file(
        DIST / "api" / "index.html", description="API catalogue and symbol search"
    ).decode("utf-8")
    if "Search symbols" not in api_index:
        raise ValueError("API catalogue is missing the Pydocs symbol search")

    for source in packages:
        distribution = source["distribution"]
        base = DIST / "api" / distribution
        require_file(base / "index.html", description=f"{distribution} API page")
        markdown = require_file(
            DIST / "api" / f"{distribution}.md",
            description=f"{distribution} Markdown API page",
        )
        require_file(
            base / "llms.txt", description=f"{distribution} llms.txt"
        )
        inventory = require_file(
            base / "objects.inv", description=f"{distribution} Sphinx inventory"
        )
        if not inventory.startswith(b"# Sphinx inventory version 2"):
            raise ValueError(f"{distribution} objects.inv has an invalid header")

        symbols = json.loads(
            require_file(
                base / "symbols.json", description=f"{distribution} symbol catalog"
            ).decode("utf-8")
        )
        if symbols.get("package") != source["name"]:
            raise ValueError(
                f"{distribution} symbol catalog identifies {symbols.get('package')!r}, "
                f"expected {source['name']!r}"
            )
        if symbols.get("base") != f"api/{distribution}" or not symbols.get("symbols"):
            raise ValueError(f"{distribution} symbol catalog is empty or has the wrong base")

        expected_source = (
            f"github.com/{source['repository']}/blob/{source['revision']}/"
        )
        rendered_pages = "".join(
            page.read_text(encoding="utf-8")
            for page in base.rglob("*.html")
        )
        if expected_source not in rendered_pages:
            raise ValueError(
                f"{distribution} source links do not use pinned commit {source['revision']}"
            )
        if not markdown.strip():
            raise ValueError(f"{distribution} Markdown API page is empty")
        print(
            f"API ok: {distribution} {source['version']} at {source['revision']} "
            f"({len(symbols['symbols'])} symbols)"
        )


class LinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.hrefs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag != "a":
            return
        for name, value in attrs:
            if name == "href" and value:
                self.hrefs.append(value)


def validate_internal_links() -> None:
    missing: list[str] = []
    for page in DIST.rglob("*.html"):
        parser = LinkParser()
        parser.feed(page.read_text(encoding="utf-8"))
        for href in parser.hrefs:
            parsed = urlsplit(href)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            path = unquote(parsed.path)
            candidate = DIST / path.lstrip("/")
            if path.endswith("/") or not candidate.suffix:
                candidate = candidate / "index.html"
            try:
                candidate.resolve().relative_to(DIST.resolve())
            except ValueError:
                continue
            if not candidate.is_file():
                missing.append(f"{page.relative_to(DIST)} -> {href}")

    if missing:
        raise ValueError("broken internal links:\n  " + "\n  ".join(missing[:20]))
    print("internal links ok")


def validate_search() -> None:
    require_file(DIST / "pagefind" / "pagefind.js", description="Pagefind search runtime")
    index_files = list((DIST / "pagefind").glob("*.pf_meta"))
    if not index_files:
        raise ValueError("Pagefind search index metadata is missing")


def main() -> None:
    try:
        validate_routes()
        validate_api_sources()
        validate_internal_links()
        validate_search()
    except (OSError, ValueError, json.JSONDecodeError) as error:
        raise SystemExit(f"documentation output validation failed: {error}") from error
    print("documentation output validation passed")


if __name__ == "__main__":
    main()
