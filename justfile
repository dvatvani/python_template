# Template maintenance tasks (see https://just.systems/)

set shell := ["bash", "-euc"]

[private]
default:
  @just --list

# Lint the template test suite
check:
    uv lock --check
    uv run ruff format --check
    uv run ruff check

# Render projects from the template and check they build, lint and pass their tests
test *args:
    uv run pytest -n auto {{args}}

# Tag the committed template locally after the release checks pass
tag-template: check test
    @test -z "$(git status --porcelain)" || { echo "Commit or stash changes first"; exit 1; }
    version=$(uv version --short); grep -Fxq "## v$version" CHANGELOG.md && git tag -a "v$version" -m "Template v$version"
