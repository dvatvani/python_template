# Template changelog

## v1.0.0

- New libraries support Python 3.13 and later by default. Existing projects retain their single-version policy. To opt in after upgrading a library, run `uvx copier update --defaults -d multi_python=true` on a clean checkout, then `uv lock` and test your supported versions.
- Libraries export `hello` and include a typing marker. Review any custom edits to the previous example main module when updating.
- Added an analysis starter, an optional MIT licence and stricter package name validation. Repeated separators now collapse to one. Review package paths if your previous name contained multiple separators.
- `just check` leaves sources untouched. Use `just fix` to apply fixes.
- `just release` now commits and tags locally. Review before running `just publish` to push.
