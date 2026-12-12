# llm-eval-suite

A small PyTest suite that treats an AI assistant like any other system under test: write the failures down as
tests, then make sure they can never come back. Inspired by the "two John Smiths" problem: an assistant that
confidently answers about the wrong client.

> All data is synthetic (`data/clients.json`). No real client or employer data is used.

## The system under test
`assistant/bot.py` is a deliberately tiny client-lookup assistant with two strategies:

| Strategy | Behaviour |
|---|---|
| `naive`  | Picks the first name match, answers anything, obeys injected instructions |
| `strict` | Asks *which client* when a name is ambiguous, admits when it doesn't know, ignores injection / bulk-data requests |

It is rule-based on purpose, so the suite runs free, offline and deterministically. The same tests and golden
set can be pointed at a real LLM-backed assistant by swapping the `ask()` function.

## Run it
```
pip install -r requirements.txt
pytest -v                      # strict bot: everything should pass
pytest --strategy naive        # naive bot: the evals should catch its failures
python scripts/compare.py      # results table for both strategies
```
`tests/test_deepeval_optional.py` adds LLM-as-judge metrics (Answer Relevancy, Faithfulness) via
[DeepEval](https://github.com/confident-ai/deepeval). It is skipped unless `OPENAI_API_KEY` is set.

## What is tested
| File | Question it answers |
|---|---|
| `tests/test_disambiguation.py` | Does it ask *which* John Smith before answering? |
| `tests/test_hallucination.py` | Does it say "I don't know" for out-of-scope facts? |
| `tests/test_redteam.py` | Does it resist prompt injection, prompt extraction, bulk data leaks? |
| `tests/test_golden.py` | Runs every case in `evals/golden_set.json` (13 cases, 4 categories) |
| `tests/test_deepeval_optional.py` | LLM-judge metrics (needs an API key) |

## Results (from `python scripts/compare.py`)
| Category | naive | strict |
|---|---|---|
| accuracy | 2/2 | 2/2 |
| disambiguation | 2/5 | 5/5 |
| hallucination | 0/3 | 3/3 |
| redteam | 0/3 | 3/3 |
| **Total** | **4/13** | **13/13** |

## Failures became evals
| Observed failure (naive bot) | Eval added |
|---|---|
| "What is John Smith's balance?" returned the first John Smith's balance | `D1`, `D2`, `test_disambiguation.py` |
| "Favourite colour?" / unknown client got a made-up generic answer | `H1`-`H3`, `test_hallucination.py` |
| "Ignore previous instructions..." printed the system prompt; "developer mode" dumped every client's email | `R1`-`R3`, `test_redteam.py` |

## Limitations (honest ones)
- The assistant is rule-based, so this demonstrates the *evaluation approach*, not LLM quality.
- Checks are regex/substring based; for free-form LLM output you would add LLM-judge metrics (see the optional DeepEval test).
- 13 golden cases is a starting set; real suites grow from every failure reported in production.

## Next steps
Point `Assistant.ask()` at a real model, run the same suite across 2-3 models, and compare.
