from __future__ import annotations

import os

import pytest

from hounds.process import _SECRET_NAMES


@pytest.fixture(autouse=True)
def _isolate_ambient_secret_env(monkeypatch: pytest.MonkeyPatch) -> None:
    """Prevent host/CI runner env vars from leaking into hermetic redaction tests."""
    for name in list(os.environ):
        upper = name.upper()
        if any(part in upper for part in _SECRET_NAMES):
            monkeypatch.delenv(name, raising=False)
