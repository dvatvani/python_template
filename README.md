# Python Project Template

A Copier template for bootstrapping modern Python projects with a reproducible workflow: `uv`, `ruff`, `ty`, and tests.

## Why this template
- Start fast with a clean `src/` layout and starter modules.
- Generate a typed library, a [Typer](https://typer.tiangolo.com/) CLI or a data analysis project with a runnable marimo notebook.
- Keep quality automated with linting, formatting, typing, and tests.
- Use reproducible environments and lockfiles for reliable builds.
- Get GitHub Actions CI and weekly Dependabot updates out of the box.
- Preview with `just release-preview`, commit and tag locally with `just release`, then push explicitly with `just publish`.

## Technology stack
- [Copier](https://copier.readthedocs.io/) for project scaffolding and updateable generation.
- [uv](https://docs.astral.sh/uv/) for dependency management, virtual environments, lockfiles, and packaging via `uv_build`.
- [ruff](https://docs.astral.sh/ruff/) for linting and formatting.
- [ty](https://docs.astral.sh/ty/) for type checking.
- `pre-commit` to run hooks before commits.
- `pytest` and `pytest-cov` for tests and coverage.
- [Commitizen](https://commitizen-tools.github.io/commitizen/) for Conventional Commits, versioning, and changelog automation.
- `AGENTS.md.jinja` to generate a project-specific `AGENTS.md` during scaffolding and keep coding-agent instructions consistent across projects.

## Quick start

You need Git and Bash (Git Bash on Windows). Development uses Python 3.15. New libraries default to Python 3.13 or later and run CI on 3.13, 3.14 and 3.15. Applications use 3.15. You can opt into an MIT licence during setup.

### 1. Install [`uv`](https://github.com/astral-sh/uv)

Installation instructions are [here](https://docs.astral.sh/uv/getting-started/installation/).
It's recommended to install the latest version from [github releases](https://github.com/astral-sh/uv/releases).

If you have already installed `uv`, please ensure you're using the latest version by running `uv self update`.

### 2. Install [`just`](https://just.systems/)

`just` runs the generated project's tasks. Install it with your system package manager (e.g. `brew install just`) or via `uv`:

```bash
uv tool install rust-just
```

### 3. Create the project using [copier](https://github.com/copier-org/copier):

Launch the following command and answer carefully to the prompts:

```bash
uvx copier copy https://github.com/dvatvani/python_template.git <desired_path>
```

> [!IMPORTANT]
> Copier always generates a `.copier-answers.yml` file. Commit the file with the other files and **never** change it manually.

### 4. Setup and first push

```bash
cd <desired_path>
git init --initial-branch=main
just install
git add .
git commit -m "feat: first commit"
gh repo create <github_username>/<project_slug> --private --source=. --push
```

If you don't use the [GitHub CLI](https://cli.github.com/), create the repository on github.com and push to it instead:

```bash
git remote add origin <remote_repository_URL>
git push --set-upstream origin main
```

## Working in a generated project

- Run `just check` to inspect files, `just fix` to apply fixes and `just test -x` to stop at the first failure.
- Run `just ci` for checks, tests and packaging. Use `just update` to upgrade dependencies and run CI.
- In analysis projects, run `just notebook` to edit the notebook or `just analyse` to write a sample CSV. The analysis dependency group is installed by default. Use `uv sync --no-group analysis` to omit it.

## Update an existing project
1. Move inside your project and make sure that there are no local changes (in case you have local changes, commit or stash them).

2. Pull in the latest version of the template with:
   ```bash
   just update-template
   ```
   This runs `uvx copier@latest update --defaults` (re-using your previous answers) followed by `uv lock`.
3. Resolve any conflicts and commit the changes.

## Developing the template

The template has its own test suite (in `tests/`, using [pytest-copier](https://github.com/noirbizarre/pytest-copier)) which renders projects from the current working copy and checks that they:
- contain the expected files and correctly derived names,
- pass the same ruff / ty / pytest steps as the generated CI workflow,
- pass `just install`, `just check` and `just test`,
- build with `uv build`,
- install and run built wheels in isolation, and
- upgrade a customised project from the pre-release template while preserving its code, dependency, version and README edits.

Requires [`uv`](https://docs.astral.sh/uv/) and [`just`](https://just.systems/). Run the suite with:

```bash
just test
```

Lint the test suite itself with `just check`.

Both run in CI (`.github/workflows/template-ci.yaml`) on every pull request and on pushes to `main`.

## Versioning the template

Use a full Git checkout for the migration test. Set the next semantic version with `uv version` followed by the version number, add a matching heading such as `## v1.0.0` to [the changelog](CHANGELOG.md), and commit the changes. Run `just tag-template` on a clean checkout to test and create an annotated local tag. Review the tag before pushing it explicitly. Copier uses release tags when available. To try an unreleased revision use `uvx copier copy --vcs-ref HEAD . <desired_path>`.

## Acknowledgements

This template was originally based on [mameli/python_template](https://github.com/mameli/python_template).
