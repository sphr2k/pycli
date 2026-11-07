"""Typed selection with stable identities and iterfzf's bundled executable."""

from collections.abc import Callable, Sequence
from pathlib import Path

from iterfzf import BUNDLED_EXECUTABLE, iterfzf


def fzf_binary() -> Path:
    """Expose the bundled binary for advanced streaming/reload integrations."""
    return Path(BUNDLED_EXECUTABLE)


def _choose[T](
    items: Sequence[T], label: Callable[[T], str], prompt: str, multi: bool
) -> list[T]:
    if not items:
        return []
    # Numeric identities preserve duplicate labels. Escape record separators so
    # filenames cannot inject extra choices into fzf's line-based input.
    options = [
        f"{i}\t{label(item).replace(chr(10), r'\n').replace(chr(13), r'\r')}"
        for i, item in enumerate(items)
    ]
    result = iterfzf(
        options,
        multi=multi,
        prompt=prompt,
        __extra__=["--delimiter=\t", "--with-nth=2.."],
    )
    if result is None:
        return []
    rows = [result] if isinstance(result, str) else result
    return [items[int(row.split("\t", 1)[0])] for row in rows]


def select[T](
    items: Sequence[T], *, label: Callable[[T], str] = str, prompt: str = "> "
) -> T | None:
    """Choose one item; return None on cancellation or empty input."""
    selected = _choose(items, label, prompt, False)
    return selected[0] if selected else None


def select_many[T](
    items: Sequence[T], *, label: Callable[[T], str] = str, prompt: str = "> "
) -> list[T]:
    """Choose multiple items; return an empty list on cancellation."""
    return _choose(items, label, prompt, True)
