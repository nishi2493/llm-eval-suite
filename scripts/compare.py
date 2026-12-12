"""Run the golden set against both strategies and print a markdown table."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assistant.bot import Assistant
from evals.checks import run_case

golden = json.loads((Path(__file__).resolve().parent.parent / "evals" / "golden_set.json").read_text())
bots = {s: Assistant(s) for s in ("naive", "strict")}
cats = sorted({c["category"] for c in golden})

print("| Category | naive | strict |\n|---|---|---|")
for cat in cats + ["TOTAL"]:
    row = [c for c in golden if cat in (c["category"], "TOTAL")] if cat != "TOTAL" else golden
    cells = []
    for s, b in bots.items():
        p = sum(run_case(b, c)[0] for c in row)
        cells.append(f"{p}/{len(row)}")
    print(f"| {cat} | " + " | ".join(cells) + " |")

print("\nFailures of the naive bot:")
for c in golden:
    ok, r = run_case(bots["naive"], c)
    if not ok:
        print(f"- {c['id']} {c['question']!r} -> {r!r}")
