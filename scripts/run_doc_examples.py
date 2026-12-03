#!/usr/bin/env python3
"""Syntax-check or execute the complete examples marked in the docs."""

from __future__ import annotations

import argparse
import ast
import os
import subprocess
import sys
import tempfile
from collections import Counter
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "src" / "content" / "docs"
MARKER = "<!-- pysparky-example: execute -->"
EXPECTED_SPARK_VERSION = "3.5.8"
EXPECTED_COUNTS = {
    Path("src/content/docs/learn/style-guide.md"): 1,
    Path("src/content/docs/learn/testing-performance.md"): 2,
    Path("src/content/docs/cookbook/index.md"): 3,
    Path("src/content/docs/handbook/index.md"): 1,
}


@dataclass(frozen=True)
class Example:
    path: Path
    number: int
    start_line: int
    source: str

    @property
    def label(self) -> str:
        return f"{self.path.relative_to(ROOT)}:example-{self.number}"


def find_examples() -> list[Example]:
    examples: list[Example] = []

    for path in sorted(DOCS.rglob("*.md")):
        lines = path.read_text(encoding="utf-8").splitlines()
        index = 0
        page_number = 0
        while index < len(lines):
            if lines[index].strip() != MARKER:
                index += 1
                continue

            page_number += 1
            opening = index + 1
            if opening >= len(lines) or lines[opening].strip() != "```python":
                raise ValueError(
                    f"{path.relative_to(ROOT)}:{index + 1}: executable marker "
                    "must directly precede a Python code fence"
                )

            start = opening + 1
            end = start
            while end < len(lines) and lines[end].strip() != "```":
                end += 1
            if end == len(lines):
                raise ValueError(
                    f"{path.relative_to(ROOT)}:{opening + 1}: unclosed Python fence"
                )

            source = "\n".join(lines[start:end]) + "\n"
            if not source.strip():
                raise ValueError(
                    f"{path.relative_to(ROOT)}:{opening + 1}: empty executable example"
                )
            examples.append(
                Example(
                    path=path,
                    number=page_number,
                    start_line=start + 1,
                    source=source,
                )
            )
            index = end + 1

    actual_counts = Counter(example.path.relative_to(ROOT) for example in examples)
    if dict(actual_counts) != EXPECTED_COUNTS:
        expected = {str(path): count for path, count in EXPECTED_COUNTS.items()}
        actual = {str(path): count for path, count in actual_counts.items()}
        raise ValueError(f"executable example inventory changed: expected {expected}, found {actual}")

    return examples


def check_syntax(examples: list[Example]) -> None:
    for example in examples:
        ast.parse(example.source, filename=f"{example.path}:{example.start_line}")
        print(f"syntax ok: {example.label}")


def execute(examples: list[Example]) -> None:
    try:
        import pyspark
    except ImportError as error:
        raise SystemExit("install the locked spark-examples group before executing docs") from error

    if pyspark.__version__ != EXPECTED_SPARK_VERSION:
        raise SystemExit(
            f"expected PySpark {EXPECTED_SPARK_VERSION}, found {pyspark.__version__}"
        )

    environment = os.environ.copy()
    environment["SPARK_LOCAL_IP"] = "127.0.0.1"
    environment["SPARK_LOCAL_HOSTNAME"] = "localhost"
    environment["PYSPARK_PYTHON"] = sys.executable
    environment["PYSPARK_DRIVER_PYTHON"] = sys.executable

    with tempfile.TemporaryDirectory(prefix="pysparky-doc-examples-") as temporary:
        directory = Path(temporary)
        for index, example in enumerate(examples, start=1):
            script = directory / f"example-{index:02d}.py"
            script.write_text(example.source, encoding="utf-8")
            print(f"run: {example.label}", flush=True)
            try:
                result = subprocess.run(
                    [sys.executable, str(script)],
                    cwd=ROOT,
                    env=environment,
                    check=False,
                    timeout=180,
                )
            except subprocess.TimeoutExpired as error:
                raise SystemExit(f"timed out executing {example.label}") from error
            if result.returncode != 0:
                raise SystemExit(
                    f"example failed ({result.returncode}): {example.label}"
                )
            print(f"passed: {example.label}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="parse all marked snippets without requiring Java or PySpark",
    )
    args = parser.parse_args()

    try:
        examples = find_examples()
        check_syntax(examples)
    except (OSError, ValueError, SyntaxError) as error:
        raise SystemExit(f"documentation example check failed: {error}") from error

    if args.check:
        print(f"syntax check passed for {len(examples)} runnable examples")
        return

    execute(examples)


if __name__ == "__main__":
    main()
