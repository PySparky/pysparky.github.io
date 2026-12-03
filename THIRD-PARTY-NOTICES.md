# Third-party notices

Original PySparky website source and text are licensed under MIT. This notice
records the build tools and preserved asset notices; each dependency keeps its
own license.

## Static site and API extraction toolchain

The Astro site is static. Its direct Node.js packages and the exact resolved
transitive dependency graph are pinned in `package.json` and `pnpm-lock.yaml`.
The build bundles some dependency code into the deployed static assets.

| Component | Version | License | Source / license |
| --- | --- | --- | --- |
| Astro | 7.4.14 | MIT | [Versioned package metadata](https://registry.npmjs.org/astro/7.4.14) |
| Starlight | 0.43.2 | MIT | [Versioned package metadata](https://registry.npmjs.org/@astrojs%2Fstarlight/0.43.2) |
| starlight-pydocs | 0.5.1 | MIT | [Source](https://github.com/ewels/starlight-pydocs) |
| Pagefind | 1.6.0 | MIT | [Source](https://github.com/CloudCannon/pagefind/tree/v1.6.0) |
| Griffe, Griffe CLI, and Griffe Lib | 2.4.1 | ISC | [Source and license](https://github.com/mkdocstrings/griffe) |

The Python tool and example-test dependencies are locked in `uv.lock`:

| Component | Version | License | Source / license |
| --- | --- | --- | --- |
| Colorama | 0.4.6 | BSD-3-Clause | [Source](https://github.com/tartley/colorama/tree/0.4.6) |
| PySpark | 3.5.8 | Apache-2.0 | [Source](https://github.com/apache/spark/tree/v3.5.8); [LICENSE](https://github.com/apache/spark/blob/v3.5.8/LICENSE); [NOTICE](https://github.com/apache/spark/blob/v3.5.8/NOTICE) |
| Py4J | 0.10.9.9 | BSD-3-Clause | [Source](https://github.com/py4j/py4j/tree/0.10.9.9); [LICENSE](https://github.com/py4j/py4j/blob/0.10.9.9/LICENSE.txt) |
| Griffe | 2.4.1 | ISC | [Source and license](https://github.com/mkdocstrings/griffe) |
| Griffe CLI | 2.4.1 | ISC | [Source and license](https://github.com/mkdocstrings/griffe) |
| Griffe Lib | 2.4.1 | ISC | [Source and license](https://github.com/mkdocstrings/griffe) |

The `spark-examples` group exists only to execute marked synthetic examples; it
is not installed by the site builder or required by any PySparky package. The
`docs` group contains Griffe for source-based API extraction. No Spark session
is created during documentation builds.

## Preserved legacy notice asset

The static file [`assets/javascripts/LICENSE`](https://pysparky.github.io/assets/javascripts/LICENSE)
remains available for existing links from the previous Zensical site. It is a
notice file retained from Zensical UI 0.0.44, not an active JavaScript bundle.
Its upstream license records remain available here:

- Material Design icons: Apache-2.0 for most icons; the
  [collection license](https://github.com/zensical/ui/blob/v0.0.44/dist/.icons/material/LICENSE)
  identifies exceptions and MIT terms for code.
- Octicons: MIT; see the [license](https://github.com/zensical/ui/blob/v0.0.44/dist/.icons/octicons/LICENSE).
- Font Awesome Free: CC BY 4.0 for SVG/JS icons, SIL OFL 1.1 for fonts, and MIT
  for code; see its [notices](https://github.com/zensical/ui/blob/v0.0.44/dist/.icons/fontawesome/LICENSE.txt).
- Simple Icons: CC0; see the [notice](https://github.com/zensical/ui/blob/v0.0.44/dist/.icons/simple/LICENSE.md).
- Lucide: ISC for the collection, with MIT notices for Feather-derived icons;
  see its [license](https://github.com/zensical/ui/blob/v0.0.44/dist/.icons/lucide/LICENSE).
- [Bundled JavaScript notices](https://github.com/zensical/ui/blob/v0.0.44/dist/assets/javascripts/LICENSE)

The new Astro site uses system fonts. No third-party source or media is copied
into PySparky documentation pages without a provenance and license record.
