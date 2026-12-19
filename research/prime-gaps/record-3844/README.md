# Gap 3,844 at merit 27.153969354226028

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

19 December 2026

Two consecutive 62-digit primes give an earlier occurrence of gap 3,844 than [Dana Jacobsen’s 2017 entry](https://github.com/primegap-list-project/prime-gap-list/blob/a68dc29a7667f71e363991addc73060ed9e1f12d/allgaps.sql#L1927). The merit for this length increases by **0.376222748449469** or **1.404983%**.

```text
P = 30204517755201511406380607821779577423039132139463827302148227
Q = 30204517755201511406380607821779577423039132139463827302152071
Q − P = 3844
```

| Pair | Starting prime | Merit |
|---|---|---:|
| New search | P above | **27.153969354226028** |
| Dana Jacobsen, 2017 | 91908737267 × 137# / 30 − 2230 | 26.777746605776558 |

Here 137# is the product of all primes through 137. Merit equals 3,844 divided by the natural logarithm of the starting prime. Both the Prime Gap List snapshot and [CloudyGo](https://primegaps.cloudygo.com/merits.txt) listed 26.7777 for Jacobsen on 19 December 2026. The comparison uses the two exact starting integers. First occurrence, maximality and a global merit record remain unestablished.

## Verify offline

Place [check.py](check.py) and [lucas.json](lucas.json) together and run the following command with Python 3.11 or later. Only the standard library is needed.

```sh
python3 -I check.py
```

The checker verifies 70 Lucas certificates down to the prime 2. For each n it checks the complete decomposition of n − 1 and a witness a satisfying a^(n−1) ≡ 1 modulo n and gcd(a^((n−1)/r) − 1, n) = 1 for every distinct prime divisor r of n − 1. The order of a modulo each prime divisor of n must then be n − 1, proving n prime.

All 1,921 odd interior integers t fail the base-2 Fermat test, since 2^(t−1) differs from 1 modulo t. The other 1,922 interior integers are even and greater than 2. The checker also verifies the covering residues, survivor counts and merits. See [expected output](result.txt).

For independent confirmation, PARI validated [two ECPP certificates](../pursuit/proofs/s4-419228767.json) of eight and five steps. A [separate ledger](../pursuit/proofs/s4-419228767.tsv) gives 3,742 proper divisors and 101 strong compositeness witnesses. With cypari2 installed, `python3 -B make_proof.py` regenerates the Lucas certificates in a working copy.

## Reproduce the search block

[Run s4](../pursuit/logs/s4.txt) used [cover row 4](../pursuit/cover/custom.4450.137#L4). Its residues give B = 5047710951700445470001497956322601607301308106560638. The window began at W = 419228767 × 137# + B. Of 4,450 offsets, 405 survived the cover and 203 survived sieving through 7,000, below the cutoff of 209. The endpoints are W − 181 and W + 3663.

With the [search hardware and dependencies](../pursuit/README.md), run from the Project Gemini `research/prime-gaps` directory.

```sh
g++ -O3 -std=c++17 -march=native highengine/search.cpp -lgmpxx -lgmp -o /tmp/verify-3844-search
cd pursuit
/tmp/verify-3844-search 4450 4 419226048 1 209
```

The accelerated and GMP reference builds reproduced the same pair. Both selected 298 of the 16,384 windows and performed 5,052 base-2 screens in this block.
