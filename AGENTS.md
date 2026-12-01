# Repository instructions — PySparky documentation site

Read [README.md](README.md), [contribution guidance](docs/contribute.md), and
the relevant pages in `docs/` before changing public documentation.

## Repository purpose and boundaries

This repository owns the central handbook, cookbook, learning guides, and
library catalogue. Package API details remain in their owning repositories;
link to those docs instead of maintaining competing API copies. Use synthetic
examples and keep all compatibility and release claims tied to verified
evidence.

## Project tracking and recovery

Use the single private organization-level GitHub Project for strategic work
across all PySparky repositories. Keep issues in their owning repositories and
add active strategic work when you have maintainer access. Contributors without
Project access should use issues in the owning repository; board access is not
required to contribute. Do not create another organization, repository, team,
or local Kanban board. Follow the [project tracking and recovery guide](docs/contribute.md#project-tracking-and-recovery).
For substantial work, keep a private workspace `TASK.md` checklist; do not
create remote issues for temporary steps.

## Documentation checks

- Follow the pinned `mise` and `uv` setup in `README.md`.
- Keep executable examples self-contained, synthetic, bounded, and inventoried
  by `scripts/run_doc_examples.py`.
- Run `mise run check` for strict build and licensing checks. Run
  `mise run links` and `mise run examples` when relevant.
- Do not add model weights, production endpoints, credentials, private data,
  or real write operations to examples.
- Preserve each file's license and record external references in
  `PROVENANCE.md` and `THIRD-PARTY-NOTICES.md`.
