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

Install the pinned tools and locked documentation dependencies:

```sh
mise install python@3.11.18 uv@0.13.10
mise run setup
```

Preview changes at `http://127.0.0.1:8000/`:

```sh
mise run serve
```

Run the same license and strict build checks used for publishing:

```sh
mise run check
```

Check external Markdown links or execute the marked local Spark examples:

```sh
mise run links
mise run examples
```

The examples task installs the pinned Temurin JDK through mise and uses the
locked `spark-examples` uv group. It does not add Spark to the site builder or
to a PySparky package dependency.

See [Contributing](docs/contribute.md) for writing and review guidance.
