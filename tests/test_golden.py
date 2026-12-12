"""Every case in evals/golden_set.json, run through one shared checker."""
from conftest import cases
from evals.checks import run_case

import pytest

@pytest.mark.parametrize("case", cases())
def test_golden_case(bot, case):
    ok, response = run_case(bot, case)
    assert ok, f"[{case['category']}] {case['question']!r} -> {response!r}"
