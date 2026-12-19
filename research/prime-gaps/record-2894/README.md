# Gap 2,894 at merit 27.998533012437872

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

19 December 2026

A direct search found two consecutive 45-digit primes separated by 2,894. The first is smaller than the 48-digit start listed for this length in the [Prime Gap List](https://github.com/primegap-list-project/prime-gap-list/blob/a68dc29a7667f71e363991addc73060ed9e1f12d/allgaps.sql#L1452). The gain in merit is **1.742388789748442**, or **6.636118%**.

```text
P = 775869522725022636956740405609111993658237717
Q = 775869522725022636956740405609111993658240611
Q − P = 2894
```

| Pair | First prime | Merit |
|---|---|---:|
| New search | 775869522725022636956740405609111993658237717 | **27.998533012437872** |
| Craig Loizides, 2021 | 739142494882771918977702879332088521783594004257 | 26.256144222689431 |

Merit is the gap divided by the natural logarithm of its first prime. We computed both merits from the full starting integers. The [entry accepted on 19 March 2021](https://github.com/primegap-list-project/prime-gap-list/commit/45d752a65fcaf5b13f70ce3f7065e0bfbba88c59) uses 9617706002705 × 97# / 30 − 1388. The [CloudyGo table](https://primegaps.cloudygo.com/merits.txt) also showed 26.2561 for Loizides when checked on 19 December 2026 at 19:30 UTC.

This improves the published record **for this gap length** in the dated snapshot. We found no superseding entry in the public sources checked. These checks cannot establish the first occurrence of this length or priority over unpublished work. No claim of a global merit record or maximal gap is made. The Prime Gap List [accepted the result](https://github.com/primegap-list-project/prime-gap-list/commit/8f7d3d0fd608a336227032332ebc05b97083b51c) on 19 December 2026 under the discoverer code `FreemanS`.

## Check the proof

Run this command in the directory containing [check.py](check.py) and [lucas.json](lucas.json). It needs only standard Python 3.11 or newer and works offline.

```sh
python3 -I check.py
```

The [expected output](result.txt) gives both merits to 30 decimal places. The verification has two parts.

1. **Prime endpoints.** For each integer n in the Lucas certificate, the checker verifies a complete product of recursively proved prime powers equal to n − 1, using 2 as the base case. A witness a satisfies a^(n−1) ≡ 1 modulo n. For each prime factor r of n − 1, the checker verifies gcd(a^((n−1)/r) − 1, n) = 1. Thus the order of a modulo any prime divisor of n is n − 1. That divisor must be at least n, proving n prime. The two proofs use 52 certificates in total.
2. **Composite interior.** Of the 2,893 interior integers, 1,447 are even and greater than 2. For each of the other 1,446 integers t, the checker verifies 2^(t−1) mod t ≠ 1. Fermat's little theorem therefore rules out every odd interior integer.

For an independent check, PARI validated [two ECPP certificates](../campaign/proofs/m6-336519909.json). A [separate ledger](../campaign/proofs/m6-336519909.tsv) of 2,818 proper divisors and 75 failed strong probable-prime tests covers the same interior. The Lucas proof can be regenerated with `python3 -B make_proof.py` in a working copy with cypari2 installed.

## Reconstruct the discovery

[Run m6](../campaign/logs/m6.txt) used the sixth [97# mutation](../campaign/cover/custom.2850.97#L6), with 97# the product of the primes through 97. The residue choices are listed below in increasing prime order.

```text
0 1 2 6 6 11 8 8 13 28 11 32 24 32 25 33 30 37 15 61 17 43 46 39 71
```

Solving B ≡ −r(q) mod q for every prime q in the cover gives B = 1304761495701003123521324848171640108. With m = 336519909 and A = 97# = 2305567963945518424753102147331756070, the window begins at W = mA + B. We found P = W − 21 and Q = W + 2873. Of 2,850 offsets, 286 survived the initial cover and exactly 135 survived sieving through 7,000, equal to the cutoff. Both endpoints were outside the window, so completing the outward search mattered.

The block of 16,384 windows beginning at multiplier 336508712 reproduced the result with both the original and optimized implementations. It selected 408 windows and performed 5,457 individual base-2 screens.

## Repeat the winning block

From the Project Gemini `research/prime-gaps` directory on a machine meeting the [search requirements](../campaign/README.md), run

```sh
g++ -O3 -std=c++17 -march=native fast154/search154.cpp -lgmpxx -lgmp -o /tmp/verify-2894-search
cd campaign
/tmp/verify-2894-search 6 336508712 1 135
```

Look for the row containing multiplier 336519909. The [standalone checker](check.py) above works without the search software or a compatible vector processor.
