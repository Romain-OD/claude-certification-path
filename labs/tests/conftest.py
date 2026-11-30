import pytest

from support_desk import server


@pytest.fixture(autouse=True)
def fresh_store():
    """Every test starts from data/store.json."""
    server.reset_store()
