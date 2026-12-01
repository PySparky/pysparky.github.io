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

Use the single organization-level GitHub Project **PySparky development** for
planned work across all PySparky repositories. Keep issues in their owning
repositories, add planned work to the shared project, and do not create a
second organization, repository, or local Kanban board. Follow the
[project tracking and recovery guide](docs/contribute.md#project-tracking-and-recovery).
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
