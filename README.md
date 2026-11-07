# pycli

Small shared building blocks for personal Python CLIs. Python 3.15, uv,
Cyclopts, Rich, iterfzf and platformdirs. iterfzf bundles fzf in its wheels.

## Use from another project

```toml
[project]
dependencies = ["pycli"]

[tool.uv.sources]
pycli = { git = "https://github.com/sphr2k/pycli", tag = "v0.1.0" }
```

A complete entry point:

```python
from pycli import App, Console, run

app = App(help="My tool")


@app.command
def hello(name: str = "world") -> None:
    Console().print(f"Hello {name}", markup=False)


def main() -> None:
    run(app)
```

Register `main` through your project's `[project.scripts]` and install it with
`uv tool install .`. `App` is Cyclopts' App, with its native command, default
command and help APIs. `Console` and `track` are Rich exports.

`select(items, label=str)` returns an item or None. `select_many` returns a list.
Duplicate labels retain their identity; cancellation is empty. `fzf_binary()`
exposes the bundled executable for streaming and reload integrations.
`confirm(message, yes=False)` defaults to no. Raise `CliError` for expected
failures: `run` prints them to stderr and exits 1; interruptions exit 130.
Unexpected exceptions retain their traceback. Cache/config paths are available
through `user_cache_path` and `user_config_path` from platformdirs.

Development configuration does not propagate to consumers: give each tool its
own Ruff, Pyrefly and pytest setup. This package does not impose config discovery,
domain models or file operations.

## Develop

```sh
uv sync --locked
uv run ruff check .
uv run ruff format --check .
uv run pyrefly check
uv run pytest
uv build
```
