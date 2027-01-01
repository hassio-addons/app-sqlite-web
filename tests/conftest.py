"""What SQLite Web needs to start."""

import sqlite3

import pytest
from pytest_homeassistant_app import AppDefaults


@pytest.fixture
def app_defaults() -> AppDefaults:
    """It opens the database of Home Assistant, so there has to be one."""
    with sqlite3.connect(":memory:") as connection:
        connection.execute("CREATE TABLE states (state TEXT)")
        database = connection.serialize()
    return {"files": {"/homeassistant/home-assistant_v2.db": database}}
