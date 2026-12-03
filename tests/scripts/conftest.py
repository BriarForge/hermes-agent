"""Keep the hand-off tests off the developer's desktop.

The tests run the real ``posix.sh``, whose ``notify_fallback`` calls
``notify-send``, ``zenity`` or ``kdialog``. With a live session those show real
"Hermes update" popups for updates that never happened.
"""

import pytest


@pytest.fixture(autouse=True)
def _no_desktop_session(monkeypatch, tmp_path_factory):
    # An unreachable address, not an unset one: libdbus falls back to
    # $XDG_RUNTIME_DIR/bus when the variable is missing.
    gone = tmp_path_factory.getbasetemp() / "no-session-bus"
    monkeypatch.setenv("DBUS_SESSION_BUS_ADDRESS", f"unix:path={gone}")
    monkeypatch.delenv("DISPLAY", raising=False)
    monkeypatch.delenv("WAYLAND_DISPLAY", raising=False)
