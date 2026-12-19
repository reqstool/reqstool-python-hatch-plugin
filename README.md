# reqstool-python-hatch-plugin

[![Commit Activity](https://img.shields.io/github/commit-activity/m/reqstool/reqstool-python-hatch-plugin?label=commits&style=for-the-badge)](https://github.com/reqstool/reqstool-python-hatch-plugin/pulse)
[![GitHub Issues](https://img.shields.io/github/issues/reqstool/reqstool-python-hatch-plugin?style=for-the-badge&logo=github)](https://github.com/reqstool/reqstool-python-hatch-plugin/issues)
[![License](https://img.shields.io/github/license/reqstool/reqstool-python-hatch-plugin?style=for-the-badge&logo=opensourceinitiative)](LICENSE)
[![Build](https://img.shields.io/github/actions/workflow/status/reqstool/reqstool-python-hatch-plugin/build.yml?style=for-the-badge&logo=github)](https://github.com/reqstool/reqstool-python-hatch-plugin/actions/workflows/build.yml)
[![PyPI](https://img.shields.io/pypi/v/reqstool-python-hatch-plugin?style=for-the-badge&logo=pypi)](https://pypi.org/project/reqstool-python-hatch-plugin/)

Requirements traceability for developers and AI agents, from requirement to code to passing test.

The reqstool Hatch plugin is a build hook that runs during `hatch build`. It scans your code for [reqstool-python-decorators](https://reqstool.github.io/reqstool-python-decorators/) `@Requirements` and `@SVCs`, writes `annotations.yml`, and appends a `reqstool_config.yml` to the sdist. The [reqstool](https://reqstool.github.io/reqstool-client/) client reads the result.

## Install

Requires Python 3.13 or later. Declare the plugin as a dependency of the build hook in `pyproject.toml`:

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.hatch.build.hooks.reqstool]
dependencies = ["reqstool-python-hatch-plugin"]
```

Your build tool installs it into the build environment. This works with `hatch build` and `python -m build`.

## Example

Configure the hook in the same table:

```toml
[tool.hatch.build.hooks.reqstool]
dependencies = ["reqstool-python-hatch-plugin"]
sources = ["src", "tests"]
test_results = ["build/**/junit.xml"]
dataset_directory = "docs/reqstool"
```

Build:

```bash
hatch build
```

## Documentation

The [reqstool-python-hatch-plugin documentation](https://reqstool.github.io/reqstool-python-hatch-plugin/) covers the install options, the files in the sdist, the status check and all options.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE).
