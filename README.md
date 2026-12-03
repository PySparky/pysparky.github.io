# PySparky Documentation

This repository is the source for the PySparky engineering handbook, PySpark
style guide, cookbook, and library catalogue. The published site is
<https://pysparky.github.io/>.

PySparky is an independent project. The documentation teaches native PySpark
first and links to each library's canonical API documentation. Original work in
this repository is licensed under MIT; see [LICENSE](LICENSE). Third-party
material and dependencies retain their original licenses; see
[THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).

## Work locally

Install the pinned tools, prepare the pinned API sources, and install the
locked site dependencies:

```sh
mise install python@3.11.18 uv@0.13.10 node@22.23.5 pnpm@12.26.0
mise run docs:sources
mise run docs:install
```

Preview changes at the local Astro development URL:

```sh
mise run docs:dev
```

Build and validate the static site and generated API references:

```sh
mise run docs:check
```

Check external Markdown links or execute the marked local Spark examples:

```sh
mise run links
mise run examples
```

The examples task installs the pinned Temurin JDK through mise and uses the
locked `spark-examples` uv group. It does not add Spark to the site builder or
to a PySparky package dependency.

See [Contributing](src/content/docs/contribute.md) for writing and review
guidance. The site uses Astro and Starlight; Python API pages are generated
from commit-pinned package sources by starlight-pydocs and Griffe.
