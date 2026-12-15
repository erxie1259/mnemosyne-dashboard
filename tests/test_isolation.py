from __future__ import annotations

import os
from pathlib import Path

import pytest

import config
import dashboard_core


@pytest.fixture(scope="module", autouse=True)
def live_dashboard_environment(tmp_path_factory):
    """Stand in for a shell that already points at a dashboard in use."""
    live = tmp_path_factory.mktemp("live")
    with pytest.MonkeyPatch.context() as patch:
        patch.setenv("HERMES_HOME", str(live / "hermes"))
        patch.setenv("MNEMOSYNE_DASHBOARD_CONFIG", str(live / "config.json"))
        patch.setenv("MNEMOSYNE_DASHBOARD_DB", str(live / "mnemosyne.db"))
        yield live


def test_default_paths_stay_in_the_test_folder(tmp_path):
    paths = [
        Path.home(),
        config.hermes_home(),
        config.default_db_path(),
        config.config_path(),
        dashboard_core.default_db_path(),
        dashboard_core.plugin_data_dir(),
    ]
    assert [path for path in paths if not path.is_relative_to(tmp_path)] == []


def test_saving_config_leaves_the_live_folder_empty(live_dashboard_environment):
    config.save_config(host="127.0.0.1", password="secret")
    assert os.listdir(live_dashboard_environment) == []
