# Third-party notices

Original PySparky website source and text are licensed under MIT. This notice
does not change the license of third-party software, fonts, or icons used to
build or render the site.

## Locked documentation and example-test dependencies

The `docs` dependency group builds the site. The separate `spark-examples`
group is used only to execute the marked synthetic examples; it is not a site
builder or a dependency of any PySparky package. Versions and hashes are
recorded in [`uv.lock`](uv.lock); each component retains its own license.

| Component | License | Source / license |
| --- | --- | --- |
| Zensical 0.1.4 | MIT | [Source and license](https://github.com/zensical/zensical/tree/v0.1.4) |
| Zensical UI 0.0.44 | MIT | [Source and license](https://github.com/zensical/ui/tree/v0.0.44) |
| Click 8.5.1 | BSD-3-Clause | [Source and license](https://github.com/pallets/click/tree/8.5.1) |
| Jinja2 3.1.6 | BSD-3-Clause | [Source and license](https://github.com/pallets/jinja/tree/3.1.6) |
| MarkupSafe 3.0.4 | BSD-3-Clause | [Source and license](https://github.com/pallets/markupsafe/tree/3.0.4) |
| pathspec 1.1.1 | MPL-2.0 | [Source and license](https://github.com/cpburnz/python-pathspec/tree/v1.1.1) |
| PyYAML 6.0.4 | MIT | [Source and license](https://github.com/yaml/pyyaml/tree/6.0.4) |
| Tomli 2.5.0 | MIT | [Source and license](https://github.com/hukkin/tomli/tree/2.5.0) |
| PyMdown Extensions 13.1.2 | MIT | [Source and license](https://github.com/facelessuser/pymdown-extensions/tree/13.1.2) |
| Python-Markdown 3.11.4 | BSD-3-Clause | [Source and license](https://github.com/Python-Markdown/markdown/tree/3.11.4) |
| Pygments 2.21.0 | BSD-2-Clause | [Source and license](https://github.com/pygments/pygments/tree/2.21.0) |
| PySpark 3.5.8 | Apache-2.0 | [Source](https://github.com/apache/spark/tree/v3.5.8); [LICENSE](https://github.com/apache/spark/blob/v3.5.8/LICENSE); [NOTICE](https://github.com/apache/spark/blob/v3.5.8/NOTICE) |
| Py4J 0.10.9.9 | BSD-3-Clause | [Source](https://github.com/py4j/py4j/tree/0.10.9.9); [LICENSE](https://github.com/py4j/py4j/blob/0.10.9.9/LICENSE.txt) |

This table lists the full locked dependency set (excluding the non-installed
local project entry) in `uv.lock`. The PySpark distribution's upstream
`LICENSE`/`NOTICE` retain notices for bundled components; Py4J is also listed
as a locked dependency above. The generated site includes the Zensical UI
JavaScript attribution file at
[`assets/javascripts/LICENSE`](https://pysparky.github.io/assets/javascripts/LICENSE);
it retains notices for bundled browser libraries. Review lockfile updates for
changes in package source or license before deployment.

## Theme icon assets

The theme sets `font: false` and uses system fonts, so the site does not request
fonts from Google Fonts.

Zensical UI packages multiple icon collections. The site uses the Material
Design icon set for search and color-scheme controls. Icon files retain their
upstream terms, including Apache-2.0 for Material Design icons. Other packaged
collections are not intentionally referenced by the site.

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

These links describe the files distributed with the pinned UI version. If the
site builder, UI, icon set, or bundle changes, verify the included assets and
update this notice before deployment.
