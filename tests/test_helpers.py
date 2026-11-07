from unittest.mock import patch

import pytest

from pycli import App, CliError, confirm, fzf_binary, run, select, select_many


def test_duplicate_labels_keep_identity():
    items = [object(), object()]
    with patch("pycli.selection.iterfzf", return_value="1\tsame"):
        assert select(items, label=lambda _: "same") is items[1]


def test_selection_cancellation_and_empty():
    with patch("pycli.selection.iterfzf", return_value=None) as picker:
        assert select([]) is None
        picker.assert_not_called()
        assert select_many(["a"]) == []


def test_multi_selection_order_and_escaped_labels():
    with patch("pycli.selection.iterfzf", return_value=["1\tb", "0\ta"]) as picker:
        assert select_many(["a\nline", "b"]) == ["b", "a\nline"]
        assert picker.call_args.args[0][0] == "0\ta\\nline"


def test_bundled_binary():
    assert fzf_binary().is_file()


def test_expected_error(capsys):
    app = App()

    @app.default
    def fail():
        raise CliError("[literal] failure")

    with pytest.raises(SystemExit) as exc:
        run(app, [])
    assert exc.value.code == 1
    assert "[literal] failure" in capsys.readouterr().err


def test_interrupt():
    app = App()

    @app.default
    def stop():
        raise KeyboardInterrupt

    with pytest.raises(SystemExit) as exc:
        run(app, [])
    assert exc.value.code == 130


def test_yes_does_not_prompt():
    with patch("pycli.runtime.Confirm.ask") as ask:
        assert confirm("Proceed?", yes=True)
        ask.assert_not_called()
