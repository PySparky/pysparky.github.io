# Learn PySpark

Learn how PySpark behaves before adding helpers around it. The guides will
favor native DataFrame and SQL APIs, explain lazy evaluation, and call out
operations that execute work on the driver or cluster.

## Start here

- [Getting started](getting-started.md): a small, local Spark example and the
  compatibility limits verified so far.
- [PySpark style guide](style-guide.md): compose native expressions and
  transformations, make null behavior explicit, and keep execution visible.
- [Cookbook](../cookbook/index.md): runnable patterns for fallback values,
  deterministic latest-row selection, and array cleanup.
- [Examples maintained in PySparky repositories](examples.md): reproducible
  Spark testing and Protobuf exercises with links to their source and tests.
- [Testing and performance](testing-performance.md): choose a test boundary,
  inspect query plans, and measure an explicit Spark action carefully.

The standalone testing and Protobuf repositories give you complete local
exercises today. The production handbook will be published here after its
examples and compatibility claims are verified.
