# (c) 2026 Vlad-Andrei Pomirleanu
import os, pytest
from omega.runtime import setup


@pytest.fixture(scope="session")
def device():
    return setup(os.environ.get("SIGMA_BACKEND", "cpu"))
