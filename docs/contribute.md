# Contributing

PySparky libraries are separate projects with their own versions, dependencies,
tests, and API documentation. Start in the repository that owns the behavior
you want to change. Check its README, `AGENTS.md`, current issues, pull
requests, and working tree before editing.

## Engineering expectations

- Prefer PySpark's public DataFrame and SQL APIs, and keep transformations
  composable and lazy where practical.
- Make actions, session creation, network access, and other I/O explicit.
- Define null behavior, errors, supported versions, and dependency impact.
- Use synthetic local test data. Never use production data or perform
  production writes in tests.
- Use the repository's pinned `mise` and `uv` workflow and run its checks.
- Keep documentation examples runnable and describe relevant side effects.

## Runnable documentation examples

Put a complete synthetic Python example in a fenced block and add
`<!-- pysparky-example: execute -->` immediately before the fence. Mark only
self-contained snippets that create and stop their own local Spark session,
include explicit schemas, and assert bounded expected output. Keep public data
synthetic; never run production writes or use credentials in an example.

Run `mise run check` for the syntax inventory and strict site build. Use
`mise run links` for external Markdown links and `mise run examples` to execute
marked snippets with the pinned Spark/Python/Java tuple. Update the example
inventory in `scripts/run_doc_examples.py` when runnable documents are added.

## Licensing and provenance

New original code and documentation default to MIT. Do not infer or change a
file's license from package metadata alone. Preserve existing licenses, notices,
and grants; identify the source and license of any reused code, text, examples,
or media. See [the licensing policy](about/licensing.md).

Open a focused issue or pull request in the owning repository. Include the
behavior changed, dependency and compatibility impact, documentation, tests,
and any release implications. Follow the repository's review and branch
protection rules.
