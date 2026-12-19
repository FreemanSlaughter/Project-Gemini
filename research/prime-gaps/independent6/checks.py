"""Stratify the backtest and compare screening costs with the 359# paired runs."""
import csv
import sys
from pathlib import Path


def rows(path):
    with Path(path).open(encoding="ascii") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def controls(row, name):
    h = [tuple(map(int, s.split(":"))) for s in row[name].split()]
    assert sum(n for z, n in h) == 128
    return sum(n for z, n in h if z <= 635)


cases = rows(sys.argv[1])
reference = {r["gap"]: r for r in cases if int(r["shift"]) == -320}
assert len(reference) == 227
print("bound cases single_K32 union_K32 draws single_controls union_controls")
for label, predicate in [("<=359", lambda p: p <= 359), (">359", lambda p: p > 359)]:
    cohort = {g for g, r in reference.items() if predicate(int(r["bound"]))}
    passes = [r for r in cases if r["gap"] in cohort and int(r["pairs_clear"]) >= 32
              and int(r["adjusted_count"]) <= 635]
    single = sum(int(r["shift"]) == -320 for r in passes)
    combined = len({r["gap"] for r in passes})
    simulations = [sum(controls(reference[g], key) for g in cohort)
                   for key in ("control_adjusted_hist", "control_union_adjusted_hist")]
    print(label, len(cohort), single, combined, len(cohort) * 128, *simulations)

paired = [r for r in rows(sys.argv[2]) if r["run"] in ("e1", "e2", "e3", "e4")]
print("prefix selected screens above16 above18")
for k in (0, 32):
    group = [r for r in paired if int(r["prefix_pairs"]) == k]
    assert len(group) == 4
    n, s, a, b = [sum(int(r[key]) for r in group)
                  for key in ("selected", "screens", "above16", "above18")]
    print(k, n, s, a, b)
    if k == 0:
        p = 2 * n / s
print("K predicted_screens_per_selection")
for k in (24, 32, 40, 48, 64):
    print(k, f"{(1 + (1 - p)**(2*k))/p:.4f}")
