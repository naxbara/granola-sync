"""The CLI must survive printing characters the console cannot encode.

On 2026-12-01 a cp1252 console got a warning with U+FFFD in it: console.print
raised UnicodeEncodeError and a sync that had written every note exited 1.
"""

from __future__ import annotations

import io
import sys

from rich.console import Console

from granola_sync.cli import tolerate_unencodable_output


def _cp1252_stream() -> io.TextIOWrapper:
    return io.TextIOWrapper(io.BytesIO(), encoding="cp1252", errors="strict")


def test_unencodable_text_is_replaced_not_raised(monkeypatch):
    out, err = _cp1252_stream(), _cp1252_stream()
    monkeypatch.setattr(sys, "stdout", out)
    monkeypatch.setattr(sys, "stderr", err)

    tolerate_unencodable_output()

    console = Console(file=sys.stdout, force_terminal=False, legacy_windows=False)
    console.print("Index warning: Hodge�s choir \U0001f3b5")
    sys.stderr.write("log: �\n")
    out.flush()
    err.flush()

    assert b"Hodge?s choir ?" in out.buffer.getvalue()
    assert err.buffer.getvalue().startswith(b"log: ?")


def test_streams_without_reconfigure_are_left_alone(monkeypatch):
    monkeypatch.setattr(sys, "stdout", io.StringIO())
    monkeypatch.setattr(sys, "stderr", io.StringIO())
    tolerate_unencodable_output()  # must not raise
