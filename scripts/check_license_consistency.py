#!/usr/bin/env python3
"""Check source and package license declarations for this documentation repo."""

from __future__ import annotations

import sys
import tomllib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def fail(message: str) -> None:
    print(f"license check failed: {message}", file=sys.stderr)
    raise SystemExit(1)


def read(path: str) -> str:
    target = ROOT / path
    if not target.is_file():
        fail(f"required file is missing: {path}")
    return target.read_text(encoding="utf-8")


def main() -> None:
    try:
        project = tomllib.loads(read("pyproject.toml"))["project"]
        lock = tomllib.loads(read("uv.lock"))
    except (KeyError, tomllib.TOMLDecodeError) as error:
        fail(f"invalid project or lock metadata: {error}")

    if project.get("license") != "MIT":
        fail("pyproject.toml must declare MIT")
    if "LICENSE" not in project.get("license-files", []):
        fail("pyproject.toml must include LICENSE in license-files")
    if not read("LICENSE").startswith("MIT License\n"):
        fail("LICENSE must contain the MIT License text")

    readme = " ".join(read("README.md").split())
    if "Original work in this repository is licensed under MIT" not in readme:
        fail("README.md must scope the MIT license to original work")
    if "THIRD-PARTY-NOTICES.md" not in readme:
        fail("README.md must link to third-party notices")

    provenance = read("PROVENANCE.md")
    if "under the MIT License" not in provenance:
        fail("PROVENANCE.md must record the license for original work")
    if "applicable license" not in provenance:
        fail("PROVENANCE.md must require license records for reused work")

    notices = read("THIRD-PARTY-NOTICES.md")
    published_notices = read("docs/about/third-party-notices.md")
    packages = {package["name"].lower().replace("_", "-"): package for package in lock.get("package", [])}
    dependency_groups = tomllib.loads(read("pyproject.toml")).get("dependency-groups", {})
    docs_group = dependency_groups.get("docs", [])
    normalized_group = [dependency.lower() for dependency in docs_group]
    for package_name in ("zensical", "pymdown-extensions"):
        package = packages.get(package_name)
        if package is None:
            fail(f"{package_name} is not present in uv.lock")
        locked_requirement = f"{package_name}=={package['version']}"
        if locked_requirement not in normalized_group:
            fail(f"the docs dependency group must pin {locked_requirement}")

    spark_group = [
        dependency.lower()
        for dependency in dependency_groups.get("spark-examples", [])
    ]
    if "pyspark==3.5.8" not in spark_group:
        fail("the spark-examples group must pin pyspark==3.5.8")

    for license_name in ("Apache-2.0", "CC BY 4.0", "SIL OFL 1.1", "CC0", "ISC"):
        if license_name not in notices:
            fail(f"THIRD-PARTY-NOTICES.md must retain the {license_name} icon notice")

    required_notices = {
        "zensical": ("Zensical", "MIT"),
        "zensical-ui": ("Zensical UI", "MIT"),
        "click": ("Click", "BSD-3-Clause"),
        "jinja2": ("Jinja2", "BSD-3-Clause"),
        "markupsafe": ("MarkupSafe", "BSD-3-Clause"),
        "pathspec": ("pathspec", "MPL-2.0"),
        "pyyaml": ("PyYAML", "MIT"),
        "tomli": ("Tomli", "MIT"),
        "pymdown-extensions": ("PyMdown Extensions", "MIT"),
        "markdown": ("Python-Markdown", "BSD-3-Clause"),
        "pygments": ("Pygments", "BSD-2-Clause"),
        "py4j": ("Py4J", "BSD-3-Clause"),
        "pyspark": ("PySpark", "Apache-2.0"),
    }
    local_package_name = project["name"].lower().replace("_", "-")
    unlisted_packages = sorted(set(packages) - set(required_notices) - {local_package_name})
    if unlisted_packages:
        fail(f"add license inventory entries for new lockfile packages: {', '.join(unlisted_packages)}")

    for package_name, (display_name, license_name) in required_notices.items():
        package = packages.get(package_name)
        if package is None:
            fail(f"{package_name} is not present in uv.lock")
        inventory_entry = f"{display_name} {package['version']} | {license_name}"
        if inventory_entry not in notices:
            fail(f"THIRD-PARTY-NOTICES.md must identify {inventory_entry}")

    for package_name in (
        "PySpark 3.5.8",
        "Apache-2.0",
        "Py4J 0.10.9.9",
        "BSD-3-Clause",
    ):
        if package_name not in published_notices:
            fail(f"published third-party notice must identify {package_name}")

    ui_version = packages["zensical-ui"]["version"]
    for collection, notice_file in (
        ("material", "LICENSE"),
        ("octicons", "LICENSE"),
        ("fontawesome", "LICENSE.txt"),
        ("simple", "LICENSE.md"),
        ("lucide", "LICENSE"),
    ):
        upstream_path = (
            f"https://github.com/zensical/ui/blob/v{ui_version}/"
            f"dist/.icons/{collection}/{notice_file}"
        )
        if upstream_path not in notices:
            fail(f"THIRD-PARTY-NOTICES.md must link the {collection} license for UI {ui_version}")

    javascript_notice = (
        f"https://github.com/zensical/ui/blob/v{ui_version}/"
        "dist/assets/javascripts/LICENSE"
    )
    if javascript_notice not in notices:
        fail(f"THIRD-PARTY-NOTICES.md must link bundled JavaScript notices for UI {ui_version}")

    print("License consistency check passed (MIT source scope, metadata, provenance, and locked notices).")


if __name__ == "__main__":
    main()
