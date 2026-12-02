import pytest

from storage.db import HistoryDB


@pytest.fixture
def db(tmp_path):
    return HistoryDB(path=tmp_path / "test.db")
