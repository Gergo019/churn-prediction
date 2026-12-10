# Devlog

Newest first.

## 2026-12-10, #1: workflow setup

- Created the public repo with an MIT licence and the Python `.gitignore`, and added ignores for data, `.env` and MLflow output, so raw data and secrets can never be committed by accident.
- Wrote `CONTRIBUTING.md`: PR-only changes to `main`, one issue per branch, Conventional Commits with a "why" in the body, and squash merges, so the history explains itself.
- Added PR and issue templates and a CI workflow (ruff + pytest) with actions pinned by commit SHA, so every change is reviewed against the same checklist and checks.
- Added grouped Dependabot updates with a 14-day cooldown, to keep dependencies current without a stream of single-package PRs.
