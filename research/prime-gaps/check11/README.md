# Checking the maximal prime-gap threshold

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

The [Prime Gap List snapshot](https://github.com/primegap-list-project/prime-gap-list/commit/a68dc29a7667f71e363991addc73060ed9e1f12d) marks 85 of 130,947 listed gaps as maximal. The largest of those is **1,854**. A strict new maximum must exceed every earlier gap, so the next one has even length **at least 1,856**. Equal lengths do not count.

| Published gap | Lower prime | Upper prime | Listed credit | Status in the snapshot |
|---:|---:|---:|---|---|
| [1,854](record1854.json) | 101412319996363309069 | 101412319996363310923 | RobSmith, 2026 | Maximal |
| [1,858](listed1858.json) | 39422251630462640179641871 | 39422251630462640179643729 | Loizides, 2021 | First occurrence unknown, maximality unestablished |

Among rows with length above 1,854, the [catalogue comparison](comparison.txt) finds the earliest listed start at length 1,858. Its existence bounds the start of the next strict maximal gap from above. It leaves open whether another gap exceeds 1,854 sooner. Establishing maximality requires ruling out every earlier gap at least as large as the candidate. The [two verifications](verified.txt) establish the individual consecutive-prime pairs. We rely on the published search history for the maximal status of 1,854.

## Independent verification

From this directory, use Python 3.12. The following commands require only the standard library. The comparison reads the [archived catalogue](../records/allgaps.sql) after checking its digest.

```sh
python3 -IBSO gap.py verify record1854.json listed1858.json | cmp - verified.txt
python3 -BOS compare.py | cmp - comparison.txt
python3 -BOS test.py
```

To generate a certificate for an individual gap, supply the lower prime and the length. Creation uses SymPy 1.14. The self-contained checker verifies the result before writing it and replays the saved data afterwards.

```sh
python3 -B gap.py create 101412319996363309069 1854 example.json
python3 -IBSO gap.py verify example.json
```

## How the proof works

The [checker](gap.py) uses exact integer arithmetic. Only the displayed merit, the gap divided by the natural logarithm of the lower prime, needs rounding.

1. For each endpoint n above 65,536, the certificate supplies a base a and all distinct prime divisors of n − 1. Recursive checks prove the divisors prime. Trial division handles smaller integers. Removing every power of each supplied divisor must leave 1.
2. The checker requires a raised to n − 1 to equal 1 modulo n, and a raised to (n − 1)/r to differ from 1 modulo n for each listed prime divisor r. The order of a is then n − 1. This gives n − 1 distinct units modulo n, proving n prime by the Lucas criterion.
3. Entry j of the zero-based interior array describes the integer m = lower + 1 + j. A positive entry must be a proper divisor of m greater than 1. A negative entry gives the negative of a base that witnesses compositeness by a failed strong probable-prime test. The array must contain exactly one entry for each intervening integer.

The [tests](test.py) exercise altered endpoint proofs, missing and invalid witnesses, a known strong pseudoprime, a missing interior prime, repeated JSON keys and the exceptional gap from 2 to 3. Turning off Python assertions leaves all verification checks in place.
