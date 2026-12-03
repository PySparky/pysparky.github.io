---
title: "Third-party notices"
---

The PySparky original source and text in this repository are MIT licensed.
Build tools, dependencies, and theme assets keep their own licenses. The
versioned inventory and upstream license links are maintained in the
repository's [THIRD-PARTY-NOTICES.md](https://github.com/PySparky/pysparky.github.io/blob/main/THIRD-PARTY-NOTICES.md).

The static site is built with Astro, Starlight, and starlight-pydocs. Pagefind
provides local full-text search; Griffe extracts Python API source. Their
versions and the locked dependency inventory are recorded in the repository's
package lock and third-party notice file. The previous Zensical-generated
JavaScript notice remains available at
[/assets/javascripts/LICENSE](https://pysparky.github.io/assets/javascripts/LICENSE)
for existing links. No third-party source or media is copied into PySparky
documentation pages without a provenance and license record.

The locked `docs` group contains Griffe 2.4.1 and its CLI/library components
under ISC, plus Colorama under BSD-3-Clause. The separate `spark-examples`
group includes PySpark 3.5.8 under Apache-2.0 and Py4J 0.10.9.9 under
BSD-3-Clause only to execute marked synthetic examples. Those packages are
not dependencies of the site builder or any PySparky package. The complete
inventory links their upstream source, licenses, and bundled notices.
