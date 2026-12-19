# Earlier start for gap 2,818 at merit 27.231342222589

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

19 December 2026

Two consecutive 45-digit primes give an earlier occurrence of gap **2,818** than [Spielaur’s 2015 entry](https://github.com/primegap-list-project/prime-gap-list/blob/a68dc29a7667f71e363991addc73060ed9e1f12d/allgaps.sql#L1414). The merit increases by **0.572519308276077**, or **2.147579%**.

```text
P = 875788207098494450686130736906191855537137633
Q = 875788207098494450686130736906191855537140451
Q − P = 2818
```

| Source | Starting prime | Merit |
|---|---:|---:|
| This search | 875788207098494450686130736906191855537137633 | 27.231342222589286 |
| Spielaur, 2015 | 8083001535361010126621226066046546624982078809 | 26.658822914313209 |

Merit is the gap divided by the natural logarithm of the lower prime. [CloudyGo](https://primegaps.cloudygo.com/merits.txt) listed 26.6588 for 2,818 on 19 December 2026 at 22:48 UTC. We compared the two starting primes as integers. This proves an improvement over the entry checked, without establishing first occurrence, maximality or an overall merit record.

## Independent proof

With the [checker](check.py) and [certificates](lucas.json) in the same directory, run the following command using Python 3.11 or newer. It works offline using the standard library.

```sh
python3 -I check.py
```

The checker verifies 58 recursive Lucas certificates for both endpoints, with 2 as the base case. At each node n it checks the complete prime decomposition of n − 1. A witness a satisfies a^(n−1) ≡ 1 modulo n and gcd(a^((n−1)/r) − 1, n) = 1 for every distinct prime divisor r of n − 1. The order of a modulo each prime divisor of n must be n − 1, proving n prime.

Of the 2,817 integers strictly between the endpoints, 1,409 are even and greater than 2. Every one of the other 1,408 integers t fails 2^(t−1) ≡ 1 modulo t. The [expected output](result.txt) includes the exact old and new starts, their merits and the percentage change. [make_proof.py](make_proof.py) can regenerate the Lucas certificates with cypari2.

## How the search found the gap

The [targeted search](../rescue7/README.md) used [row 2](../rescue7/cover/custom.2820.97#L2) of the 97# cover. The symbol 97# is the product of all primes through 97. The 2,820-integer window began at

```text
W = 379857900 × 97# + 2006874107448109336735260391474685311
P = W − 678
Q = W + 2140
```

The fixed congruences left 284 candidates. Sieving through 7,000 left 130, under the cutoff of 137. The first 13 pairs of positions nearest the midpoint were composite. Q was the 27th surviving position on the right. A 32-pair early stop at this midpoint would have rejected the window. The left side eventually ran out of candidates, so the search extended beyond the window to find P. Restricting the search to pairs inside the window would have missed the improvement.

To reproduce the search block using [GCC, GMP and AVX-512](../highengine/README.md), run from the parent directory.

```sh
python3 -B filter5/build.py --wheel 97 -o /tmp/gap2818
(cd rescue7 && /tmp/gap2818 2820 2 379847232 1 137 13)
```

The block contained 16,384 windows. It selected 959, stopped early on 947 and used 6,603 base-2 screens.

## Decimal log

```text
2818 27.231342222589 875788207098494450686130736906191855537137633
```

## Additional checks

The [independent verification](independent/README.md) proves both endpoints again with Lucas sequences based on n + 1 and reconstructs the pattern’s predicted probability. Gap 2,818 ranked 19th among 440 lengths with eligible placements on this row. The proof of the gap is independent of that estimate.

The [PARI ECPP certificates](../expansion/proofs/s2-379857900.json) have five and three steps. The [separate compositeness ledger](../expansion/proofs/s2-379857900.tsv) covers all 2,817 intervening numbers with 2,733 proper divisors and 84 strong compositeness witnesses. See [the original search log](../expansion/logs/s2.txt).
