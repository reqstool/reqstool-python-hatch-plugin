# reqstool-python-hatch-plugin

A Hatch build hook (entry point `reqstool`, in `pyproject.toml`) that, for a project using
[reqstool-python-decorators](https://github.com/reqstool/reqstool-python-decorators):

1. `initialize`: generates `build/reqstool/annotations.yml` from the decorated source (`HATCH_PLUGIN_001`).
2. `finalize`: appends a `reqstool_config.yml` to the sdist `.tar.gz` (`HATCH_PLUGIN_002`). It lists the dataset
   files and the configured `test_results` glob patterns. The result XML files themselves are not bundled.

## Layout

- `src/reqstool_python_hatch_plugin/hooks.py`: registers the hook with Hatch.
- `src/reqstool_python_hatch_plugin/build_hooks/reqstool.py`: `ReqstoolBuildHook`, all the logic.
- `tests/unit/`: plain pytest. The hook is hard to drive without Hatch, so coverage here is thin.
- `tests/e2e/`: builds a real sdist of the fixture project (marker `e2e`).
- `tests/fixtures/test_project/`: a small self-contained project (`mypackage`) with its own `REQ_001`/`SVC_001`,
  a `docs/reqstool/` dataset and a committed `build/test-results/junit.xml`. It is the input for the e2e tests.
  It is excluded from pytest collection (`norecursedirs`) and from `scripts/generate_annotations.py`, so its
  requirements never mix with this repo's own.
- `docs/reqstool/`: this repo's own requirements and SVCs. The tests link to them with `@SVCs(...)`.

## Running tests

```bash
hatch run dev:pytest                    # everything; e2e skips itself if no wheel is found
hatch run dev:pytest tests/unit         # unit only
hatch build --target wheel              # prerequisite for e2e: writes dist/reqstool_python_hatch_plugin-*.whl
hatch run dev:pytest -m e2e             # e2e only
```

The e2e test installs the wheel from `dist/` into a throwaway venv and runs `hatchling build --target sdist`
on a copy of the fixture project. Rebuild the wheel after changing anything under `src/`, or the e2e test
exercises the old code.

## Changing plugin output

There are no golden files to regenerate. The e2e test asserts on the tarball contents and on
`annotations.yml` / `reqstool_config.yml` (see `EXPECTED_IN_TARBALL` and the `REQ_001`/`SVC_001` checks).
When output changes on purpose, edit those assertions, and the fixture project's `pyproject.toml` if a new
config key is involved.

## Conventions

- Black and flake8 at line length 120.
- Behaviour changes go through OpenSpec (`openspec/specs/`); see `CONTRIBUTING.md` for setup.
