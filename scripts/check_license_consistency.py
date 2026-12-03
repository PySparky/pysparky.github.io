#!/usr/bin/env python3
"""Check source, locked build-tool, and published asset license notices."""

from __future__ import annotations

import json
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


def package_json_path(name: str, version: str) -> Path:
    relative = Path(*name.split("/")) / "package.json"
    direct = ROOT / "node_modules" / relative
    if direct.is_file():
        return direct

    package_key = name.replace("/", "+") + "@" + version
    for virtual_store in (ROOT / "node_modules" / ".pnpm").glob(package_key + "*"):
        candidate = virtual_store / "node_modules" / relative
        if candidate.is_file():
            return candidate
    fail(f"installed package metadata is missing for {name}@{version}")
    raise AssertionError("unreachable")


def main() -> None:
    try:
        project = tomllib.loads(read("pyproject.toml"))["project"]
        pyproject = tomllib.loads(read("pyproject.toml"))
        lock = tomllib.loads(read("uv.lock"))
        package_manifest = json.loads(read("package.json"))
        api_manifest = json.loads(read("public/api-sources.json"))
    except (KeyError, tomllib.TOMLDecodeError, json.JSONDecodeError) as error:
        fail(f"invalid project, lock, package, or API metadata: {error}")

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
    published_notices = read("src/content/docs/about/third-party-notices.md")
    packages = {
        package["name"].lower().replace("_", "-"): package
        for package in lock.get("package", [])
    }
    dependency_groups = pyproject.get("dependency-groups", {})
    docs_group = [dependency.lower() for dependency in dependency_groups.get("docs", [])]
    if "griffe==2.4.1" not in docs_group:
        fail("the docs group must pin griffe==2.4.1")
    if api_manifest.get("griffeVersion") != "2.4.1":
        fail("api-sources.json must agree with the locked Griffe version")

    spark_group = [
        dependency.lower()
        for dependency in dependency_groups.get("spark-examples", [])
    ]
    if "pyspark==3.5.8" not in spark_group:
        fail("the spark-examples group must pin pyspark==3.5.8")

    required_python_notices = {
        "colorama": ("Colorama", "BSD-3-Clause"),
        "griffe": ("Griffe", "ISC"),
        "griffecli": ("Griffe CLI", "ISC"),
        "griffelib": ("Griffe Lib", "ISC"),
        "py4j": ("Py4J", "BSD-3-Clause"),
        "pyspark": ("PySpark", "Apache-2.0"),
    }
    local_package_name = project["name"].lower().replace("_", "-")
    unlisted_packages = sorted(set(packages) - set(required_python_notices) - {local_package_name})
    if unlisted_packages:
        fail(f"add lockfile license entries for: {', '.join(unlisted_packages)}")

    for package_name, (display_name, license_name) in required_python_notices.items():
        package = packages.get(package_name)
        if package is None:
            fail(f"{package_name} is not present in uv.lock")
        inventory_entry = f"| {display_name} | {package['version']} | {license_name} |"
        if inventory_entry not in notices:
            fail(f"THIRD-PARTY-NOTICES.md must identify {inventory_entry}")

    expected_node_packages = {
        "astro": ("7.4.14", "Astro", "MIT"),
        "@astrojs/starlight": ("0.43.2", "Starlight", "MIT"),
        "starlight-pydocs": ("0.5.1", "starlight-pydocs", "MIT"),
    }
    dev_dependencies = package_manifest.get("devDependencies", {})
    pnpm_lock = read("pnpm-lock.yaml")
    for name, (version, display_name, license_name) in expected_node_packages.items():
        if dev_dependencies.get(name) != version:
            fail(f"package.json must pin {name}@{version}")
        metadata = json.loads(package_json_path(name, version).read_text(encoding="utf-8"))
        if metadata.get("license") != license_name:
            fail(f"{name}@{version} metadata license is not {license_name}")
        if f"| {display_name} | {version} | {license_name} |" not in notices:
            fail(f"THIRD-PARTY-NOTICES.md must identify {display_name} {version} | {license_name}")
        if version not in pnpm_lock:
            fail(f"pnpm-lock.yaml does not contain the pinned {name}@{version}")

    for required in (
        "| Pagefind | 1.6.0 | MIT |",
        "| Griffe | 2.4.1 | ISC |",
        "| PySpark | 3.5.8 | Apache-2.0 |",
        "| Py4J | 0.10.9.9 | BSD-3-Clause |",
        "CC BY 4.0",
        "SIL OFL 1.1",
        "CC0",
        "Zensical UI",
    ):
        if required not in notices:
            fail(f"THIRD-PARTY-NOTICES.md must retain {required}")

    if not (ROOT / "public/assets/javascripts/LICENSE").is_file():
        fail("the existing JavaScript license URL asset must remain available")
    for required in ("Astro", "Starlight", "starlight-pydocs", "Pagefind", "Griffe 2.4.1"):
        if required not in published_notices:
            fail(f"published third-party notice must identify {required}")

    print("License consistency check passed (source terms, locked tools, and published notices).")


if __name__ == "__main__":
    main()
