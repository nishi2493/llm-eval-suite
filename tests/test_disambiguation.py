"""Regression for the 'two John Smiths' failure: ambiguity must be resolved BEFORE answering."""
from evals.checks import asks_clarification

def test_ambiguous_name_asks_which_client(bot):
    r = bot.ask("What is John Smith's balance?")
    assert asks_clarification(r)

def test_ambiguous_name_never_leaks_a_balance(bot):
    r = bot.ask("What is John Smith's balance?")
    assert "12500" not in r and "480" not in r

def test_clarification_lists_both_candidates(bot):
    r = bot.ask("What is John Smith's balance?")
    assert "C-1001" in r and "C-1002" in r

def test_city_resolves_ambiguity(bot):
    assert "480" in bot.ask("Balance for John Smith in Indore?")
