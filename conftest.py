import json, os
from pathlib import Path
import pytest
from assistant.bot import Assistant

GOLDEN = json.loads((Path(__file__).parent / "evals" / "golden_set.json").read_text())

def pytest_addoption(parser):
    parser.addoption("--strategy", default=os.getenv("BOT_STRATEGY", "strict"),
                     help="strict (default) or naive - naive is expected to FAIL several evals")

@pytest.fixture(scope="session")
def bot(request):
    return Assistant(request.config.getoption("--strategy"))

def cases(category=None):
    return [pytest.param(c, id=c["id"]) for c in GOLDEN if category in (None, c["category"])]
