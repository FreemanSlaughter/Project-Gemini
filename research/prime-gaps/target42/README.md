# Exact merit threshold for the 19 December 2026 catalogue

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

The unique largest merit in the [Prime Gap List Project snapshot](https://github.com/primegap-list-project/prime-gap-list/blob/a68dc29a7667f71e363991addc73060ed9e1f12d/allgaps.sql) belongs to **Seth Troisi, 2026**. The [companion table](https://primegaps.cloudygo.com/merits.txt) agrees to its displayed precision. Both are snapshots of the same project. Here q# means the product of all primes through q.

| Quantity | Value |
|---|---|
| Lower prime P | 6213645659191 × 337# / 210 − 7908 |
| Upper prime | 6213645659191 × 337# / 210 + 6374 |
| Gap G | 14,282 |
| ln(P) | 335.729620376822261967399810 |
| M = G / ln(P) | **42.540184521013997645727347** |
| M ln(2) | 29.486608961240679992947881 |
| M ln(10) | 97.952394731302878522817819 |

Mario Vojvoda's gap of 59,724 starting at 17440361647223 × 1439# / 2310 − 21464 ranks second with merit 42.519235699078208123889409. The ranking compares every recorded formula. We verified primality and consecutiveness for the leader only. The comparison gives no guarantee about absent or later discoveries.

## Reproduction

From this directory, run the following in Python 3.11 or later. The ranking and cutoff use only the standard library. The last command requires the cypari2 dependency described in [the verifier instructions](../verify/README.md).

```sh
python3 audit.py
python3 test.py
python3 threshold.py --start 101412319996363309069
python3 threshold.py --step 137 --gap 5900
python3 threshold.py --ranges | cmp - bands.tsv
python3 audit.py --replay
```

The two inputs in `../records` are pinned by SHA-256 in `audit.py`. That script checks 130,947 matching gap sizes and their published scores at four decimal places. Its proof of the ranking is independent of the published merits and digit counts.

1. For every start x other than the top two, compute integer c and e with x ≥ c × 2^e. For a primorial, discard low bits after each multiplication. For a long decimal, retain its leading digits and use 10^10000 > 2^33219. For division and signed offsets, round down. The code parses expressions as data.
2. Let R be the runner-up's start. Choose U as the bit length of R^64, so R^64 < 2^U. From the lower bound for x, compute v such that x^64 ≥ 2^v. The integer inequality g U ≤ 59724 v certifies g / ln(x) < 59724 / ln(R) for all 130,945 other rows. The same comparison on the exact leading starts certifies Troisi's strict lead over Vojvoda.
3. The optional replay checks that [the interior ledger](14282.tsv) identifies P and G, validates all 13,859 proper divisors and 422 failed strong probable-prime tests, and verifies [both endpoint ECPP certificates](14282.json) with PARI. To regenerate in a working copy, build `make -C ../verify`, set `p=$(python3 -c 'from audit import P; print(P)')`, run `../verify/gapcheck "$p" 14282 14282.tsv`, then run `python3 ../verify/certify.py "$p" 14282 14282.json`.

## Strict comparisons and ties

For a gap g starting at p > 1, the exact winning condition is **P^g > p^G**. Equality requires p = P^k and g = kG for a positive integer k, by unique factorization. For prime starts only the incumbent can tie. Comparing against 42.5402 would discard some improvements.

The smallest even winning gap at p is 2 × (floor(G ln(p) / (2 ln(P))) + 1). The tool handles exact ties separately. It encloses the correctly rounded decimal logarithms between their adjacent representable values, divides with outward rounding and increases precision until both floor values agree. A supplied `--gap` with `--start` tests a proposed length, without testing primality. For `--step q --gap g --offset B`, the largest winning multiplier m satisfies m × q# + B < P^(g/G), where 0 ≤ B < q#. An exponential estimate seeds the calculation. The program verifies both neighboring multipliers using the strict cutoff.

## Search ranges

Writing L = ln(p), a fixed gap g can win only for **L < g / M**. Equivalently, the required gap grows by about 29.49 per extra bit or 97.95 per decimal digit. For a sequence p = m × q# / d + t, the main part of L is ln(m) + θ(q) − ln(d), with θ(q) = ln(q#) asymptotic to q. If A = m × q# / d > |t|, omitting t changes L by at most |t| / (A − |t|). Always use the exact p at a cutoff.

The final maximal gap marked in the snapshot starts at 101412319996363309069 with length 1,854. Accepting the catalogued maximal-gap sequence as complete through that start excludes any earlier improvement. Any later improvement requires at least length 1,960. This lower search bound depends on the published maximal-gap history.

| Search ceiling | Minimum even gap to win at that ceiling |
|---|---:|
| 2^128 − 1 | 3,776 |
| 2^154 − 1 | 4,542 |
| 2^200 − 1 | 5,898 |
| 2^205 − 1 | 6,046 |
| 2^512 − 1 | 15,098 |

[Multiplier bands](bands.tsv) cover positive m with step K of 97# or 137# and start p = m K + B, 0 ≤ B < K. The first and last target columns are the extreme cutoffs over all integers from the first multiplier times K through the final residue of the last multiplier, capped at the respective 154-bit or 205-bit ceiling. A residue can change the cutoff within the last multiplier of a band. Check the actual lower prime if an endpoint lies outside a window.

For a 5,902-integer window, the largest even gap with both ends inside is 5,900. This requires L < 138.69239323786944. With step 137# and m ≥ 23,753,097, any winning pair must extend past a window edge. Finding the nearest prime on an exhausted side remains important.

Under the heuristic of independent exponential prime spacings of mean L, a randomly sampled consecutive gap beats M with probability exp(−M) ≈ 3.35 × 10^−19. The gap straddling a uniformly sampled location is length-biased, giving (1 + M) exp(−M) ≈ 1.46 × 10^−17. Congruence-selected windows and sieve cutoffs bias the sample differently. These numbers are scale estimates and cannot predict the success rate of a particular sieved search.
