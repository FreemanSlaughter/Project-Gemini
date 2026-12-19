"""Check reported selections with ordinary modular division.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu
"""
from bisect import bisect_left
import csv
import sys
from decimal import Decimal, getcontext
from math import isclose, isqrt, log, prod
from pathlib import Path

import numpy as np

getcontext().prec = 60
BASE = Path(__file__).resolve().parent
BOUND = 1_966_079
TARGET = Decimal("42.540184521014")
BATCH = 16_384
isprime = np.ones(BOUND + 1, bool)
isprime[:2] = False
for p in range(2, isqrt(BOUND) + 1):
    if isprime[p]:
        isprime[p*p::p] = False
primes = np.flatnonzero(isprime)
delta = np.prod(1 - 1 / primes)


def verify(P, D, U, blocks, listed):
    logrows = (BASE / f"{P}.txt").read_text().splitlines()
    with (BASE / f"{P}.tsv").open() as handle:
        rows = list(csv.DictReader(handle, delimiter="\t"))
    assert len(logrows) == 7 and len(rows) == blocks * 6
    conf = dict(zip(logrows[0].split()[::2], logrows[0].split()[1::2]))
    limits = dict(zip(logrows[1].split()[::2], logrows[1].split()[1::2]))
    first = 43_040_431
    end = first + blocks * BATCH
    assert int(conf["P"]) == P and int(limits["first"]) == first and int(limits["blocks"]) == blocks
    wheel = primes[primes <= P]
    A = prod(map(int, wheel))
    r = U * pow(A // D, -1, D) % D
    B = r * (A // D)
    assert B % D == U and int(conf["r"]) == r
    L = Decimal(first * A + B).ln()
    H = (1 + int(TARGET * L)) // 2
    K = round(1.15 * float(L) * delta)
    assert H == int(conf["H"]) and K == int(conf["K"])
    min_start = -H + H % 2
    raw_density = np.prod(1 - 1 / wheel)
    G = 1 + int(TARGET * Decimal(end * A + B).ln())
    unstruck = np.ones(2 * G, bool)
    for p in map(int, wheel):
        unstruck[(G - B) % p::p] = False
    valid = np.flatnonzero(unstruck) - G
    outer_l, outer_r = valid[valid < -H], valid[valid >= H]
    core = valid[(valid >= -H) & (valid < H)]
    assert len(core) == int(conf["wheel"])
    # Recover the actual offsets without using the packed sieve or fixed-point phases.
    q = primes[primes > P]
    a = np.array([-A % p for p in map(int, q)])
    b = np.array([-(B + min_start) % p for p in map(int, q)])
    inv2 = (q + 1) // 2
    repeated = np.flatnonzero(q < H)
    repetitions = [(repeated[q[repeated] * j < H], j) for j in range(1, 1 + H // q[0])]
    core_bits = np.zeros(H, bool)
    core_bits[(core - min_start) // 2] = True

    def sieve(m):
        bits = core_bits.copy()
        hits = ((m * a + b) % q) * inv2 % q
        bits[hits[hits < H]] = False
        for idx, j in repetitions:
            extra = hits[idx] + j * q[idx]
            bits[extra[extra < H]] = False
        return np.flatnonzero(bits) * 2 + min_start

    def score(m, x):
        # Reassemble the probability directly from endpoint distances.
        L = log(m * A + B)
        goal = 1 + int(float(TARGET) * L)
        before = outer_l[outer_l > -goal]
        after = outer_r[outer_r < goal]
        points = np.concatenate([before, x, after])
        mid = bisect_left(points, 0)
        p = 1 / (L * delta)
        rare = 1 / (L * raw_density)
        odds = np.full(len(points), rare)
        odds[len(before):len(before)+len(x)] = p
        last = np.maximum(mid + K, np.searchsorted(points, points[:mid-K] + goal))
        empty = np.insert(np.cumprod(1 - odds), 0, 1)
        contrib = odds[:mid-K] * empty[last] / empty[1:mid-K+1]
        return empty[mid+K] + contrib.sum()

    observed = {}
    counters = [dict(c=0, tests=0, changes=0, stops=0, win=0., top=(0., 0)) for i in range(3)]
    for j, row in enumerate(rows):
        block = j // 6
        i = int(row["policy"])
        assert i == (j % 6) // 2
        m, count, tests, l, h = [int(row[k]) for k in ("multiplier", "survivors", "tests", "left", "right")]
        assert first + BATCH * block <= m < first + BATCH * (block + 1)
        if j % 2:
            assert m != int(rows[j-1]["multiplier"])
        report = counters[i]
        baseline = {int(s["multiplier"]) for s in rows[block*6:block*6+2]}
        report["changes"] += m not in baseline
        report["tests"] += tests
        report["c"] += count
        probability = float(row["probability"])
        report["win"] += probability
        outcome = (count, tests, l, h, probability)
        if m in observed:
            assert outcome == observed[m]
        else:
            observed[m] = outcome
            x = sieve(m)
            assert len(x) == count
            assert isclose(probability, score(m, x), rel_tol=1e-10)
            if l:
                assert l < 0 < h and l in x and h in x
                assert len(x[(x >= l) & (x <= h)]) == tests
                assert len(x[(x > l) & (x < 0)]) >= K and len(x[(x < h) & (x > 0)]) >= K
            else:
                assert h == 0 and 0 < tests <= 2 * K
        if l:
            report["top"] = max(report["top"], ((h - l) / log(A*m + B + l), m))
        else:
            report["stops"] += 1
    deltas = []
    for m, (_, _, l, h, _) in observed.items():
        if l:
            g = h - l
            deltas.append(g / log(A*m + B + l) - listed[g])
    assert max(deltas) < -0.0001
    print(f"{P}#  multiplier range {first}–{end-1}  windows {blocks*BATCH}  distinct shortlisted {len(observed)}")
    print(f"distinct completed pairs {len(deltas)}  largest merit minus listed merit {max(deltas):.6f}")
    for i, report in enumerate(counters):
        saved = logrows[i+2].split()
        assert list(map(int, saved[:5])) == [i] + [report[k] for k in ("changes", "c", "tests", "stops")]
        assert isclose(report["win"], float(saved[5]), rel_tol=1e-12)
        merit, m = report["top"]
        assert m == int(saved[6]) and isclose(merit, float(saved[7]), rel_tol=1e-12)
        time = float(conf["setup"]) + float(limits["common"]) + sum(map(float, saved[8:10]))
        assert isclose(time, float(saved[10]), rel_tol=1e-10)
        assert isclose(report["win"] / time, float(saved[11]), rel_tol=1e-10)
        print(f"policy {i}  mean survivors {report['c']/(blocks*2):.2f}  completed {blocks*2-report['stops']}  best {merit:.12f}")
    # Resample whole blocks jointly to preserve within-block overlaps.
    # Hold observed costs per screen and per block fixed.
    modeled = np.array([float(row["probability"]) for row in rows]).reshape(blocks, 3, 2).sum(axis=2)
    screens = np.array([int(row["tests"]) for row in rows]).reshape(blocks, 3, 2).sum(axis=2)
    fixed = float(conf["setup"]) + float(limits["common"]) + np.array(
        [float(row.split()[8]) for row in logrows[2:5]])
    per_test = np.array([float(row.split()[9]) for row in logrows[2:5]]) / screens.sum(axis=0)
    # Leave timing variability out of this sensitivity check.
    def rates(idx):
        return modeled[idx].sum(axis=1) / (fixed + per_test * screens[idx].sum(axis=1))
    resample = np.random.default_rng(P).integers(blocks, size=(4000, blocks))
    boot = rates(resample)
    ratios = boot[:, 2] / boot[:, 0]
    low, high = np.quantile(ratios, [0.025, 0.975])
    print(f"policy 2/0 modeled hits per charged CPU second, block resampling range {low:.3f}–{high:.3f}")
    m, l, h, lo, hi = map(int, logrows[5].split()[1:])
    assert lo == A*m+B+l and hi == A*m+B+h and observed[m][2:4] == (l,h)
    assert m == max(rep["top"] for rep in counters)[1]
    print(f"best m {m}  gap {hi-lo}  merit {Decimal(hi-lo)/Decimal(lo).ln():.15f}")
    print(f"lower {lo}\nupper {hi}")
    if (BASE / f"proof{P}.tsv").exists():
        with (BASE / f"proof{P}.tsv").open() as f:
            assert next(f).split() == ["gap-v1", str(lo), str(hi-lo)]


if __name__ == "__main__":
    catalogue = Path(sys.argv[1]) if len(sys.argv) > 1 else BASE.parent / "records" / "merits.txt"
    with catalogue.open() as fp:
        listed = {int(g): float(x) for g, x, *_ in map(str.split, fp) if g}
    verify(577, 210, 53, 384, listed)
    verify(977, 2310, 157, 168, listed)
