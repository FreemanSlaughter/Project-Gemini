# Gap 4,266 at merit 30.188030432268305

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

19 December 2026

The search found two consecutive 62-digit primes separated by 4,266. The starting prime has three fewer digits than the one in [Dana Jacobsen's 2017 entry](https://github.com/primegap-list-project/prime-gap-list/blob/a68dc29a7667f71e363991addc73060ed9e1f12d/allgaps.sql#L2138). The new pair raises merit by **1.425289041793422**, or **4.955331%**, for this gap length.

```text
P = 23551312167636006257383281558685260235803052522916282348313521
Q = 23551312167636006257383281558685260235803052522916282348317787
Q − P = 4266
```

| Pair | Lower endpoint | Merit |
|---|---|---:|
| New search | P above | **30.188030432268305** |
| Dana Jacobsen, 2017 | 77568827299 × 139# / 30 − 1436 | 28.762741390474883 |

The symbol # denotes the product of the primes through the indicated number. Merit is 4,266 divided by the natural logarithm of the first prime. The comparison uses both exact integers. The Prime Gap List and [CloudyGo](https://primegaps.cloudygo.com/merits.txt) still gave 28.7627 for Jacobsen on 19 December 2026 at 19:37 UTC.

The improvement is relative to this published list. We did not establish the first occurrence of the length, a new maximal gap or a global merit record. No external submission was sent.

## Verify offline

Run the following command in the directory containing [check.py](check.py) and [lucas.json](lucas.json) with Python 3.11 or newer. No additional libraries are needed.

```sh
python3 -I check.py
```

See [result.txt](result.txt) for the expected output including 30 decimal places of merit. The proof uses two facts.

1. **Lucas primality criterion.** Each of 70 certificates supplies a complete prime-power decomposition of n − 1 and a witness a. The checker recursively verifies the primes in that decomposition down to 2. It checks that a^(n−1) ≡ 1 modulo n and gcd(a^((n−1)/r) − 1, n) = 1 for every prime r dividing n − 1. The order of a modulo any prime divisor of n must therefore equal n − 1. Such a divisor must be at least n, proving n prime.
2. **Fermat's little theorem.** The checker computes 2^(t−1) modulo t for all 2,132 odd integers between the endpoints. Each result differs from 1, establishing compositeness. All 2,133 remaining interior integers are even and greater than 2.

To regenerate the Lucas certificates in a working copy with cypari2 installed, run `python3 -B make_proof.py`. As a separate check, PARI validated [two ECPP certificates](../campaign/proofs/t7-326884462.json) with five steps each. A [second interior ledger](../campaign/proofs/t7-326884462.tsv) has 4,152 proper divisors and 113 failed strong tests.

## Reconstruct the discovery

The result came from [run t7](../campaign/logs/t7.txt), the first pattern changing three extra residues in the 137# cover. Its [covering row](../campaign/cover/custom.3950.137#L7) excludes one offset per prime in increasing order.

```text
0 0 0 6 0 5 16 3 17 18 12 16 17 11 23 48 15 12 27 4 5 7 77 30 60 85 49 84 50 95 125 113 122
```

Solving B ≡ −r(q) modulo each prime q gives B = 63310695301602710679030829818648783170230094227510980. The window begins at W = 326884462 × 137# + B. Its 3,950 offsets contained 353 candidates after the cover, then 179 after sieving through 7,000, below the cutoff of 181. The two primes occur at W − 679 and W + 3587.

To repeat the winning block on a compatible x86-64 machine, see the [hardware requirements](../campaign/README.md) and run these commands from the Project Gemini `research/prime-gaps` directory.

```sh
g++ -O3 -std=c++17 -march=native fast205/search205.cpp -lgmpxx -lgmp -o /tmp/verify-4266-search
cd campaign
/tmp/verify-4266-search 7 326869440 1 181
```

Both builds reproduced the winning multiplier 326884462. Of the 16,384 windows in this block, 276 were selected, with 4,921 individual base-2 screens.
