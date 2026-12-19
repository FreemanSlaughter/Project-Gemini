"""Retrospective prefix and sieve checks on high-merit catalogue gaps."""
import argparse
import csv
import hashlib
import itertools
import math
import random
import re
from bisect import bisect_left
from collections import Counter
from pathlib import Path

FROZEN = "0753936be962711f41447c25aa0c9fb85153b8ac746b301a503072e239c62c3c"
PRIMES = [p for p in range(2, 16385)
          if all(p % d for d in range(2, math.isqrt(p) + 1))]
SMALL = [p for p in PRIMES if p <= 359]
LARGE = [p for p in PRIMES if p > 359]
RATE = math.prod(1 - 1 / p for p in LARGE)
HALF = 7600
SHIFTS = (-640, -320, 0, 320, 640)
PAIRS = (16, 24, 32, 40, 48, 64, 80)
CUTS = (625, 630, 633, 635, 637, 640, 645, 650, 655, 660, 670)
REPS = 128
SEED = 35915200
PATTERN = "INSERT INTO gaps VALUES("


def catalogue(source):
    assert hashlib.sha256(source.read_bytes()).hexdigest() == FROZEN
    for line in source.open(encoding="utf-8"):
        if not line.startswith(PATTERN):
            continue
        row = next(csv.reader([line[len(PATTERN):].strip()[:-2]], quotechar="'"))
        width, _, _, _, _, _, _, merit, digits, expr = row
        if not (130 <= int(digits) <= 180 and float(merit) >= 35):
            continue
        parts = re.fullmatch(r"(\d+)\*(\d+)#/(\d+)-(\d+)", expr.replace(" ", ""))
        a, p, b, offset = map(int, parts.groups())
        origin, rem = divmod(a * math.prod(q for q in PRIMES if q <= p), b)
        start = origin - offset
        gap = int(width)
        assert rem == 0 and 0 < offset < gap and len(str(start)) == int(digits)
        assert abs(gap / math.log(start) - float(merit)) < 0.000051
        yield gap, float(merit), p, b, start, offset


def strike(mask, q, residue):
    mask[residue::q] = bytes(len(range(residue, len(mask), q)))


def offsets(start, gap, verify):
    # Index HALF represents the lower endpoint. The largest tested window
    # starts at gap, corresponding to a center exactly at the upper endpoint.
    mask = bytearray([1]) * (gap + 2 * HALF)
    for q in SMALL:
        strike(mask, q, (HALF - start) % q)
    first = mask[:]
    for q in LARGE:
        strike(mask, q, (HALF - start) % q)
    assert mask[HALF] and mask[HALF + gap]
    inside = [j for j in range(1, gap) if mask[HALF + j]]
    if verify:
        for j in [0, *inside, gap]:
            n = start + j
            assert (pow(2, n - 1, n) == 1) == (j == 0 or j == gap)
    return first, mask, inside


def controls(first, gap, offset):
    # Simulate one shared sieve for all shifts, preserving the covariance.
    rng = random.Random(SEED + gap)
    left, right = offset + min(SHIFTS), offset + max(SHIFTS) + 2 * HALF
    base = first[left:right]
    shifts = [offset + t - left for t in SHIFTS]
    adjustments = [round((base.count(1, x, x + 2 * HALF) - 1098) * RATE)
                   for x in shifts]
    one, union = Counter(), Counter()
    for _ in range(REPS):
        mask = base[:]
        for q in LARGE:
            # Draw residues relative to the window with shift -320.
            strike(mask, q, (rng.randrange(q) + shifts[1]) % q)
        scores = [mask.count(1, x, x + 2 * HALF) - d
                  for x, d in zip(shifts, adjustments)]
        one[scores[1]] += 1
        union[min(scores)] += 1
    return one, union


def histogram(hist):
    return " ".join(f"{z}:{n}" for z, n in sorted(hist.items())) or "-"


def analyze(args):
    data = list(catalogue(args.catalogue))
    assert len({row[0] for row in data}) == len(data) == 228
    totals = Counter()
    uniform = Counter()
    unfiltered = Counter()
    real, adjusted, randoms = Counter(), Counter(), Counter()
    union_real, union_adjusted, union_controls = Counter(), Counter(), Counter()
    pooled = Counter()
    with args.out.open("w", newline="", encoding="ascii") as file:
        write = csv.writer(file, delimiter="\t", lineterminator="\n").writerow
        write(["gap", "merit", "bound", "divisor", "origin_from_P", "shift",
               "center_from_P", "after359", "after16384", "pairs_clear",
               "adjusted_count", "control_adjusted_hist", "control_union_adjusted_hist"])
        for gap, merit, p, b, start, offset in data:
            first, mask, inside = offsets(start, gap, args.verify)
            totals["interior"] += len(inside)
            # All gap centers j = 1, ..., gap with P < C <= Q.
            counts = list(itertools.accumulate(mask, initial=0))
            assert min(counts[i + HALF] - counts[i]
                       for i in range(1, gap + HALF + 1)) >= max(PAIRS)
            uniform[0] += gap
            for k in PAIRS:
                # Offset j has k clear pairs iff inside[k-1] < j <= inside[-k].
                assert len(inside) >= 2 * k
                uniform[k] += inside[-k] - inside[k - 1]
            sizes = list(itertools.accumulate(first, initial=0))
            for j in range(1, gap + 1):
                cut = counts[j + 2 * HALF] - counts[j]
                size = sizes[j + 2 * HALF] - sizes[j]
                adj = cut - round((size - 1098) * RATE)
                if min(cut, adj) > 635:
                    continue
                clear = min(counts[j + HALF] - counts[HALF + 1],
                            counts[gap + HALF] - counts[j + HALF])
                for key, value in (("raw", cut), ("adjusted", adj)):
                    if value <= 635:
                        for k in (0, 32, 48):
                            pooled[key, k] += clear >= k
            raw_hits, adj_hits = [], []
            for t in SHIFTS:
                j = offset + t
                if not 1 <= j <= gap:
                    continue
                left = bisect_left(inside, j)
                clear = min(left, len(inside) - left)
                unfiltered[t, 0] += 1
                for k in PAIRS:
                    unfiltered[t, k] += clear >= k
                size = sizes[j + 2 * HALF] - sizes[j]
                cut = counts[j + 2 * HALF] - counts[j]
                adj = round((size - 1098) * RATE)
                hist, both = {}, {}
                if clear >= 32:
                    raw_hits.append(cut)
                    adj_hits.append(cut - adj)
                if t == -320:
                    assert 1 <= offset + min(SHIFTS) <= offset + max(SHIFTS) <= gap
                    hist, both = controls(first, gap, offset)
                    real[cut, clear] += 1
                    adjusted[cut - adj, clear] += 1
                    randoms.update(hist)
                    union_controls.update(both)
                write([gap, f"{merit:.4f}", p, b, offset, t, j, size, cut, clear,
                       cut - adj, histogram(hist), histogram(both)])
            if 1 <= offset - 320 <= gap and raw_hits:
                union_real[min(raw_hits)] += 1
                union_adjusted[min(adj_hits)] += 1
    print("catalogue_gaps", len(data), "interior_survivors", totals["interior"])
    print("shift crossing", *[f"K{k}" for k in PAIRS])
    for t in SHIFTS:
        print(t, unfiltered[t, 0], *[unfiltered[t, k] for k in PAIRS])
    print("pooled", uniform[0], *[uniform[k] for k in PAIRS])
    print("pooled_cut635 K0 K32 K48")
    for key in ("raw", "adjusted"):
        print(key, *[pooled[key, k] for k in (0, 32, 48)])
    print("reference_shift -320 controls", randoms.total(), "per_gap", REPS)
    print("cut raw adjusted adjusted_K32 adjusted_K48 control_adjusted "
          "union_raw_K32 union_adjusted_K32 union_control_adjusted")
    for z in CUTS:
        def count(hist, k):
            return sum(n for (v, clear), n in hist.items() if v <= z and clear >= k)
        def cdf(hist):
            return sum(n for v, n in hist.items() if v <= z)
        print(z, count(real, 0), count(adjusted, 0), count(adjusted, 32),
              count(adjusted, 48), cdf(randoms), cdf(union_real),
              cdf(union_adjusted), cdf(union_controls))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("catalogue", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--verify", action="store_true",
                        help="Replay base-2 screens on all surviving interior positions and both endpoints.")
    analyze(parser.parse_args())
