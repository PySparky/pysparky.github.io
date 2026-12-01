# Provenance

Original website source and documentation are authored for this repository
under the MIT License. The initial README and license text were written for
this repository. No code, documentation, or media from the legacy PySparky
core is included.

Guides should be independently authored, use synthetic examples, and link to
official Spark references and relevant project documentation. Record reused
material, upstream source, and applicable license in the page and
`THIRD-PARTY-NOTICES.md` before inclusion. Build dependencies and bundled theme
assets keep their own licenses; their versions and notices are documented on
the published site. The LEARN-001 and LEARN-002 examples are independently
authored against public Spark APIs; no legacy core code or third-party example
implementation was copied. PySpark and Py4J are locked only in the
`spark-examples` test group and retain their upstream licenses.

DOC-005 adds an original learning page that links to the independently
maintained `how-to-test-your-spark` and `Protobuf-example` repositories and
summarizes their public README/test entry points. No code or page text was
copied from those repositories. The linked Protobuf notebook and all other
file-specific source licenses remain governed by their own repositories.

LEARN-005 adds original testing and performance guidance. It links to the
versioned Apache Spark documentation for PySpark 3.5.8 and contains two small,
synthetic examples authored for this site; no upstream implementation or prose
is reproduced.

LEARN-006 adds original production engineering guidance and one synthetic,
executable PySpark data-quality example. It links to versioned Apache Spark
3.5.8 documentation, current Apache Iceberg documentation, and the PySparky
Iceberg-maintenance and data-quality source repositories. Those references
were consulted for API boundaries only; no third-party or legacy core code or
prose was copied. The Iceberg SQL generator remains source-only and does not
execute maintenance operations.

The repository-level `AGENTS.md` and the project-tracking addition to
`docs/contribute.md` are original PySparky guidance derived from issue #11 and
the owner's one-board decision. No third-party policy text or code was copied.
