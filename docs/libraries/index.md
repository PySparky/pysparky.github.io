# PySparky libraries

This catalogue reflects the public repositories and release state checked on
2026-12-01. GitHub source repositories are available; no GitHub releases have
been published for the listed package projects. The planned PyPI metadata
endpoints returned 404 at the time of review. The public [PySparky PyPI
page](https://pypi.org/org/pysparky/) rendered the PySparky PySpark Helper
profile without project links. These public responses do not prove that a
distribution name is available or that PySparky controls it.

| Project | Distribution | Purpose | Source and current state |
| --- | --- | --- | --- |
| Core | `pysparky` | Existing convenience library | [Repository](https://github.com/PySparky/pysparky-pyspark-helper) · [API docs](https://github.com/PySparky/pysparky-pyspark-helper/tree/main/docs). CC0-1.0 LICENSE; conflicting MIT metadata; see [licensing](../about/licensing.md). |
| Data Quality | `pysparky-data-quality` | Native validation rules and structured data quality reports | [Repository](https://github.com/PySparky/pysparky-data-quality) · [API docs](https://github.com/PySparky/pysparky-data-quality/blob/main/docs/validation-rules.md). Original package and docs are MIT; source-only. |
| AI | `pysparky-ai` | Optional adapters for distributed model inference | [Repository](https://github.com/PySparky/pysparky-ai) · [Adapter docs](https://github.com/PySparky/pysparky-ai/blob/main/docs/huggingface.md). Original package and docs are MIT; source-only. |
| Config | `pysparky-config` | Standard-library configuration helpers | [Repository](https://github.com/PySparky/pysparky-config) · [API docs](https://github.com/PySparky/pysparky-config/blob/main/docs/config-composition.md). Original package and docs are MIT; source-only. |
| Pipeline | `pysparky-pipeline` | Composable, inspectable PySpark transformation graphs | [Repository](https://github.com/PySparky/pysparky-pipeline) · [Column API](https://github.com/PySparky/pysparky-pipeline/blob/main/docs/column-pipeline.md) · [DataFrame API](https://github.com/PySparky/pysparky-pipeline/blob/main/docs/dataframe-pipeline.md). Original specification, package, and docs are MIT; source-only. |
| Vector | `pyspark-vector` | Vector expressions for PySpark | [Repository](https://github.com/PySparky/pysparky-vector) · [API README](https://github.com/PySparky/pysparky-vector/blob/main/README.md). Original package and docs are MIT; its GitHub ignore template remains CC0-1.0; source-only. |
| Iceberg Maintenance | `pyiceberg-maintenance` | SQL generation for Iceberg maintenance procedures | [Repository](https://github.com/PySparky/pyiceberg-procedure) · [API README](https://github.com/PySparky/pyiceberg-procedure/blob/main/README.md). Original package and docs are MIT; repository rename not performed; source-only. |

The repository name and distribution name can differ. “Source-only” means no
GitHub release or PyPI project was found for that distribution in this review;
it does not imply that a distribution name is available. Check each linked
repository's README for current usage, dependencies, supported versions, and
API documentation before using a library.
