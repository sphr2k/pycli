"""Consistent entry-point errors and confirmation."""

from collections.abc import Sequence

from cyclopts import App
from rich.console import Console
from rich.prompt import Confirm


class CliError(Exception):
    """An expected application error, displayed without a traceback."""


def run(app: App, args: Sequence[str] | None = None) -> None:
    """Run a Cyclopts app; leave programming errors visible for diagnosis."""
    try:
        app(None if args is None else list(args))
    except CliError as exc:
        Console(stderr=True).print(f"Error: {exc}", style="red", markup=False)
        raise SystemExit(1) from None
    except KeyboardInterrupt, EOFError:
        raise SystemExit(130) from None


def confirm(message: str, *, yes: bool = False) -> bool:
    """Ask for confirmation, defaulting to no; yes bypasses the prompt."""
    if yes:
        return True
    try:
        return Confirm.ask(message, default=False, console=Console(stderr=True))
    except EOFError:
        return False
