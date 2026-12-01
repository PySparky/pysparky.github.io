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

## Licensing and provenance

New original code and documentation default to MIT. Do not infer or change a
file's license from package metadata alone. Preserve existing licenses, notices,
and grants; identify the source and license of any reused code, text, examples,
or media. See [the licensing policy](about/licensing.md).

Open a focused issue or pull request in the owning repository. Include the
behavior changed, dependency and compatibility impact, documentation, tests,
and any release implications. Follow the repository's review and branch
protection rules.
