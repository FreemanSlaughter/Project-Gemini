# Pairing prime-neighbor tables

The pairs below come from existing published nearest-prime offsets. Their gap lengths were absent from the downloaded Prime Gap List Project and CloudyGo catalogs, each of which contained 130,947 distinct lengths. Absence in these snapshots does not establish priority of discovery, primality, or record acceptance.

| Lower and upper expressions | Length | Merit |
|---|---:|---:|
| 2^262144 − 231425 and 2^262144 + 18531 | 249956 | 1.375619055330 |
| 2^524288 − 164073 and 2^524288 + 189093 | 353166 | 0.971814797994 |
| 10^99999 − 59511 and 10^99999 + 309403 | 368914 | 1.602189166860 |
| 10^999999 − 172473 and 10^999999 + 593499 | 765972 | 0.332657745550 |

- For powers of two, [OEIS A058220](https://oeis.org/A058220) credits Matthias Baur with terms 18 and 19 in 2020. [A129786](https://oeis.org/A129786) credits Makoto Morimoto, with the terms added by Boyan Hu in 2025. These entries describe probable primes.
- For powers of ten, [A340902](https://oeis.org/A340902) explicitly pairs the two sequences. It attributes the lower endpoints to Patrick De Geest. [A096548](https://oeis.org/A096548) credits Daniel Heuer for the upper endpoint at index 5 and Kenneth Pedersen, Peter Kaiser and Patrick De Geest at index 6. The [Minimum MegaPRP project](https://www.worldofnumbers.com/megaprp.htm) gives a detailed account of the tests on the million-digit upper endpoint.
- The catalogs are [allgaps.sql](https://github.com/primegap-list-project/prime-gap-list/blob/master/allgaps.sql) and [merits.txt](https://primegaps.cloudygo.com/merits.txt). Treat them as related snapshots.

## Reproduction

Run from this directory. Place the two catalog files in a sibling folder named `records`, or pass its location with `--records`. Download source tables using the pattern [b058220.txt](https://oeis.org/A058220/b058220.txt), replacing both six-digit strings with the desired sequence number.

```sh
python3 compare.py > paired.tsv
c++ -O3 -std=c++17 factor_sieve.cpp -o factor_sieve
./factor_sieve 18 231425 18531 1000000000 | gzip -n -c > binary18.csv.gz
./factor_sieve 19 164073 189093 1000000000 | gzip -n -c > binary19.csv.gz
python3 compare.py --verify-sieve
```

For the binary pairs, the sieve covers all 50,847,534 primes through one billion. Each compressed CSV lists both endpoints and every interior offset, with a divisor when known. The verification step independently checks each positive reported divisor using Python modular exponentiation. Zero means unresolved by the sieve. For the two gaps respectively, it establishes compositeness for 243,299 of 249,955 and 343,560 of 353,165 interior integers. Neither endpoint in either pair has a prime divisor through the bound. Consecutiveness still depends on the published searches for the remaining 6,656 and 9,605 interiors.

## Searching from a published upper neighbor

The `targets` folder lists presieved lower offsets. See the main report for details of subsequent probable-prime tests. The best factorial lead was 2709! + 174457, independently tabulated as the nearest upper neighbor by [A033932](https://oeis.org/A033932) and as the first such neighbor with offset greater than 1 by [A037153](https://oeis.org/A037153). The former credits Phillip Poplin and reports Fermat and Lucas probable-prime tests. The latter credits Dana Jacobsen for this term.

```sh
bash targets/prepare.sh
python3 targets/rank.py
python3 targets/backup.py
```

This requires a C++17 compiler and GMP development libraries. The scripts read the downloaded tables for A033932, A037153, A005235, A014545 and A057704 and both gap catalogs. Each file named for a center, such as `2709.txt` (factorial) or `34913#.txt` (primorial), gives distances q and prospective gaps g for unresolved numbers center − q after a sieve through 10 million, with q up to 300,000. For primorials, [A005235](https://oeis.org/A005235) excludes the offset +1, so a positive result requires separately excluding that offset. The preselection excludes known primorial prime exceptions from [A014545](https://oeis.org/A014545) and [A057704](https://oeis.org/A057704).

The matching `.eligible` files give q, g, candidate rank, existing merit (zero for missing), and prospective merit. Even for an eligible lower PRP, **all intervening numbers must be excluded**, including those with gaps that would fail the merit filter. The reports assume independent PRP probabilities of exp(Euler–Mascheroni constant) × ln(sieve limit) / ln(center) per survivor. These assumptions are for ranking search leads only.
