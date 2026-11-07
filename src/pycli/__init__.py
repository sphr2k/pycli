"""Small, composable CLI helpers; domain logic stays in the consuming tool."""

from cyclopts import App
from platformdirs import user_cache_path, user_config_path
from rich.console import Console
from rich.progress import track

from pycli.runtime import CliError, confirm, run
from pycli.selection import fzf_binary, select, select_many

__all__ = [
    "App",
    "CliError",
    "Console",
    "confirm",
    "fzf_binary",
    "run",
    "select",
    "select_many",
    "track",
    "user_cache_path",
    "user_config_path",
]
