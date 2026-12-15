from __future__ import annotations

import os

import pytest

import dashboard_core


@pytest.fixture(autouse=True)
def isolated_home(tmp_path, monkeypatch):
    """Keep each test off the account's real Hermes home, dashboard config and embedding model."""
    # MNEMOSYNE_DASHBOARD_CONFIG wins over HERMES_HOME, so leaving it set lets save_config()
    # replace a live dashboard's config with test values.
    for name in [name for name in os.environ if name.startswith("MNEMOSYNE_")]:
        monkeypatch.delenv(name)
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("USERPROFILE", str(home))  # Path.home() reads this one on Windows
    monkeypatch.setenv("HERMES_HOME", str(tmp_path / "hermes"))
    # mnemosyne settles its model cache folder at import, before this fixture runs, so a real
    # embed() call would still download into the account's Hermes home.
    monkeypatch.setattr(dashboard_core, "_embeddings", None)
