# Contributing

Why: main always works, every change is traceable, and anyone can see why something was done.

## Branches and pull requests

- Never commit to `main`. Every change goes through a pull request.
- One issue per short-lived branch, named `<type>/<issue>-<description>`,
  for example `feat/12-cox-model`. Types: `feat`, `fix`, `refactor`, `docs`, `test`, `chore`.
- PRs start as drafts. Mark one ready only when it has a final report and CI is green on the last commit.
- Never merge a draft, and never merge while commits are still being pushed.
- Squash merge only. The PR title becomes the commit message on `main`.

## Commits

- Use Conventional Commits: `<type>(<scope>): <imperative summary>`.
- Add a body that explains why the change was made, not just what changed.
- No AI co-author or attribution lines.

## Code, data and notebooks

- Tests come with the code they test, in the same PR.
- No secrets in git. New settings go in `.env.example` with a placeholder value.
- Raw data is never committed. It is downloaded by script.
- Notebooks are numbered (`01_eda.ipynb`, `02_baseline.ipynb`, ...) and their outputs are cleared before commit.

## Records

- Every PR adds an entry to `docs/devlog.md` (newest first). Dependabot PRs are the exception.
- Notable changes go in `CHANGELOG.md` under `Unreleased`.
- New dependency versions wait 14 days before adoption, unless the update fixes a security issue.
