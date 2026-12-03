---
title: "Licensing and provenance"
---

## New PySparky work

MIT is the default for original code and documentation created for new
PySparky repositories. Each repository should keep its `LICENSE`, README scope,
package metadata, provenance record, and release checks consistent. Third-party
code, documentation, fonts, icons, and generated material keep their own terms
and notices.

The original text and source in this documentation repository are MIT licensed.
See the repository's [LICENSE](https://github.com/PySparky/pysparky.github.io/blob/main/LICENSE)
and [provenance record](https://github.com/PySparky/pysparky.github.io/blob/main/PROVENANCE.md).

## Existing core repository

The legacy [`pysparky-pyspark-helper`](https://github.com/PySparky/pysparky-pyspark-helper)
repository contains a `LICENSE` file declaring CC0-1.0. Its package metadata
declares MIT, but package metadata does not replace or override the repository's
license file or establish that every contributor's rights were transferred.
The ownership and relicensing provenance has not been established well enough
to relicense the existing implementation as MIT.

The existing CC0 grant remains available on its original terms. It is not
retroactively narrowed, revoked, or replaced by this site's MIT license. New
extracted implementations are authored independently under MIT from approved
behavioral specifications; they do not copy legacy source code or tests.

## Other repository content

Existing repositories can contain files with separate licenses:

- The `.github` public profile README and two logo images are outside the MIT
  scope while their source and rights remain unverified.
- `how-to-test-your-spark` original examples and documents are MIT; its GitHub
  Python ignore template remains CC0-1.0.
- `Protobuf-example` original schema and example work is MIT; its Spark-derived
  notebook retains Apache-2.0, and its ignore template remains CC0-1.0.
- The Vector package source and documentation are MIT; its GitHub ignore
  template remains CC0-1.0 and is not included in the wheel or source archive.
- The Pipeline specification and original package source are MIT. An external
  README image without verified provenance is excluded.

Each repository records the applicable files, source, and terms in its
provenance and notices. A repository-wide MIT label does not remove file-level
rights or obligations.

For the website build dependencies and theme assets, see
[third-party notices](/about/third-party-notices/).
