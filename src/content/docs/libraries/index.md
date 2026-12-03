---
title: "PySparky libraries"
---

This catalogue reflects the public repositories and release state checked on
2026-12-03. GitHub source repositories are available; no GitHub releases have
been published for the listed package projects. The planned PyPI metadata
endpoints returned 404 at the time of review. The public [PySparky PyPI
page](https://pypi.org/org/pysparky/) rendered the PySparky PySpark Helper
profile without project links. These public responses do not prove that a
distribution name is available or that PySparky controls it.

| Project | Distribution | Purpose | Source and current state |
| --- | --- | --- | --- |
| Core | `pysparky` | Existing convenience library | [Repository](https://github.com/PySparky/pysparky-pyspark-helper) · [API reference](https://pysparky.github.io/pysparky-pyspark-helper/). CC0-1.0 LICENSE; conflicting MIT metadata; see [licensing](/about/licensing/). |
| Data Quality | `pysparky-data-quality` | Native validation rules and structured data quality reports | [Repository](https://github.com/PySparky/pysparky-data-quality) · [Generated API reference](../api/pysparky-data-quality/). Original package and docs are MIT; source-only. |
| AI | `pysparky-ai` | Optional adapters for distributed model inference | [Repository](https://github.com/PySparky/pysparky-ai) · [Generated API reference](../api/pysparky-ai/). Original package and docs are MIT; source-only. |
| Config | `pysparky-config` | Standard-library configuration helpers | [Repository](https://github.com/PySparky/pysparky-config) · [Generated API reference](../api/pysparky-config/). Original package and docs are MIT; source-only. |
| Pipeline | `pysparky-pipeline` | Composable, inspectable PySpark transformation graphs | [Repository](https://github.com/PySparky/pysparky-pipeline) · [Generated API reference](../api/pysparky-pipeline/). Original specification, package, and docs are MIT; source-only. |
| Vector | `pyspark-vector` | Vector expressions for PySpark | [Repository](https://github.com/PySparky/pysparky-vector) · [API reference](https://pysparky.github.io/pysparky-vector/). Original package and docs are MIT; its GitHub ignore template remains CC0-1.0. |
| Iceberg Maintenance | `pyiceberg-maintenance` | SQL generation for Iceberg maintenance procedures | [Repository](https://github.com/PySparky/pyiceberg-procedure) · [Generated API reference](../api/pyiceberg-maintenance/). Original package and docs are MIT; repository rename not performed. |

The repository name and distribution name can differ. “Source-only” means no
GitHub release or PyPI project was found for that distribution in this review;
it does not imply that a distribution name is available. Check each linked
repository's README for current usage, dependencies, supported versions, and
API documentation before using a library. The central generated references
use the exact source revisions in
[`api-sources.json`](/api-sources.json).
