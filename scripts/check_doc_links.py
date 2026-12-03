#!/usr/bin/env python3
"""Check external HTTP(S) links authored in Markdown documentation."""

from __future__ import annotations

import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit, urlunsplit
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "src" / "content" / "docs"
MARKDOWN_LINK = re.compile(r"(?<!!)\[[^\]]+\]\((https?://[^\s)]+)(?:\s+[^)]*)?\)")
AUTOLINK = re.compile(r"<(https?://[^>]+)>")
CODE_FENCE = re.compile(r"```.*?```", flags=re.DOTALL)
RETRYABLE = {429, 500, 502, 503, 504}


def external_links() -> list[str]:
    links: set[str] = set()
    markdown_files = [
        ROOT / "README.md",
        ROOT / "PROVENANCE.md",
        ROOT / "THIRD-PARTY-NOTICES.md",
        *DOCS.rglob("*.md"),
    ]
    for path in sorted(markdown_files):
        markdown = path.read_text(encoding="utf-8")
        markdown = CODE_FENCE.sub("", markdown)
        links.update(MARKDOWN_LINK.findall(markdown))
        links.update(AUTOLINK.findall(markdown))
    return sorted(links)


def request_status(url: str, method: str) -> tuple[int | None, str | None]:
    request = Request(
        url,
        method=method,
        headers={"User-Agent": "PySparky-documentation-link-check/1.0"},
    )
    try:
        with urlopen(request, timeout=20) as response:
            return response.status, None
    except HTTPError as error:
        return error.code, error.reason
    except URLError as error:
        return None, str(error.reason)
    except TimeoutError:
        return None, "request timed out"


def check_link(url: str) -> tuple[str, int | None, str | None]:
    for attempt in range(4):
        status, reason = request_status(url, "HEAD")
        if status in {405, 501}:
            status, reason = request_status(url, "GET")
        if status not in RETRYABLE or attempt == 3:
            return url, status, reason
        time.sleep(2**attempt)
    return url, None, "request failed after retry"


def normalized_status_url(url: str) -> str:
    parts = urlsplit(url)
    return urlunsplit((parts.scheme, parts.netloc, parts.path, parts.query, ""))


def main() -> None:
    links = [normalized_status_url(url) for url in external_links()]
    if not links:
        print("no external Markdown links found")
        return

    failures: list[tuple[str, int | None, str | None]] = []
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = {executor.submit(check_link, url): url for url in links}
        results = [future.result() for future in as_completed(futures)]

    for url, status, reason in sorted(results):
        if status is None or status >= 400:
            failures.append((url, status, reason))
            print(f"FAIL {status or 'network error'} {url}: {reason}")
        else:
            print(f"OK {status} {url}")

    if failures:
        print(f"{len(failures)} of {len(links)} external links failed", file=sys.stderr)
        raise SystemExit(1)
    print(f"checked {len(links)} unique external Markdown links")


if __name__ == "__main__":
    main()
