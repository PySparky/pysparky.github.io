#!/usr/bin/env python3
"""Check out the exact public package revisions used by the central API site."""

from __future__ import annotations

import json
import subprocess
import sys
import tomllib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "public" / "api-sources.json"
DESTINATION = ROOT / ".api-sources"


def run(arguments: list[str], *, cwd: Path | None = None) -> str:
    result = subprocess.run(
        arguments,
        cwd=cwd,
        text=True,
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    if result.returncode:
        raise RuntimeError(f"command failed: {' '.join(arguments)}\n{result.stdout}")
    return result.stdout.strip()


def existing_checkout(path: Path, repository: str, revision: str) -> bool:
    if not path.exists():
        return False
    if not path.is_dir() or not (path / ".git").exists():
        raise RuntimeError(f"refusing to replace non-repository path: {path}")
    current = run(["git", "-C", str(path), "rev-parse", "HEAD"])
    dirty = run(["git", "-C", str(path), "status", "--porcelain"])
    if current != revision or dirty:
        raise RuntimeError(
            f"{repository} checkout at {path} is not clean at pinned revision "
            f"{revision}; current={current}, dirty={bool(dirty)}. Preserve it and "
            "choose another API source directory."
        )
    return True


def verify_package_metadata(path: Path, source: dict[str, str]) -> None:
    metadata_path = path / "pyproject.toml"
    if not metadata_path.is_file():
        raise RuntimeError(f"{source['repository']} has no pyproject.toml at {path}")
    project = tomllib.loads(metadata_path.read_text(encoding="utf-8")).get("project", {})
    if project.get("name") != source["distribution"]:
        raise RuntimeError(
            f"{source['repository']} distribution name is {project.get('name')!r}; "
            f"manifest expects {source['distribution']!r}"
        )
    if project.get("version") != source["version"]:
        raise RuntimeError(
            f"{source['repository']} package version is {project.get('version')!r}; "
            f"manifest expects {source['version']!r}"
        )
    if not (path / source["search"] / source["name"].replace(".", "/")).is_dir():
        raise RuntimeError(
            f"{source['repository']} package source directory is missing: "
            f"{source['search']}/{source['name'].replace('.', '/')}"
        )


def main() -> None:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    DESTINATION.mkdir(exist_ok=True)
    for source in manifest["packages"]:
        target = DESTINATION / source["checkout"]
        if existing_checkout(target, source["repository"], source["revision"]):
            verify_package_metadata(target, source)
            print(f"verified {source['repository']} at {source['revision']}")
            continue
        url = f"https://github.com/{source['repository']}.git"
        run(["git", "clone", "--filter=blob:none", "--no-checkout", url, str(target)])
        run(["git", "-C", str(target), "fetch", "--depth=1", "origin", source["revision"]])
        run(["git", "-C", str(target), "checkout", "--detach", source["revision"]])
        verify_package_metadata(target, source)
        print(f"checked out {source['repository']} at {source['revision']}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError, json.JSONDecodeError) as error:
        print(f"API source preparation failed: {error}", file=sys.stderr)
        raise SystemExit(1) from error
