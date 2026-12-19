# Prime-gap search and record review

## A new lower start for gap 2,894

**Freeman Slaughter, University of South Florida, fslaughter@usf.edu** · 19 December 2026

Our direct search found two consecutive primes giving **merit 27.998533012438**. This improves Craig Loizides’s published 2021 value of **26.256144222689** by **6.636118%** for this length. Both endpoints and every interior composite are proved. [The discovery note and standalone Python proof](record-2894/README.md) include the comparison and search coordinates.

```text
775869522725022636956740405609111993658237717
775869522725022636956740405609111993658240611
```

The comparison uses the published Prime Gap List checked on 19 December 2026. We have not established a first occurrence or a global record. No external catalogue submission has been sent.

## Certified improvements for three published gap lengths

[Full proofs and sources](fleet/README.md) confirm three earlier starts reported by **Dejan Benko’s GapMiner V2 fleet**. Among these three, the largest gain in merit is for **19,966**, from **28.581365446097** to **28.982372263168**. The other two are **18,834** at **27.864156234382** and **17,924** at **26.500029304835**. Six endpoint certificates and 56,721 checked interior composites establish all three pairs. These results beat the 19 December 2026 catalogue entries for their lengths. Benko published the improvements on 6 December.

## Verification of Peter Kaiser's 220,224 gap

Peter Kaiser's 2013 pair runs from **10^13878 − 22767** to **10^13878 + 197457**. It raises the listed merit from **5.480459001102** to **6.891631934188**, an increase of **25.749174%** for this length. Both endpoints passed GMP and 16 strong probable-prime tests each. We checked all 220,223 interior integers using 214,394 proper divisors and 5,829 Fermat witnesses. See the [calculations and replay instructions](gap220224/README.md), [decimal endpoints](gap220224/primes.txt) and [source review](gap220224/SOURCES.md).

## Primorial candidate

**New catalogue candidate.** We found a lower probable prime at 34913# − 42677 and paired it with the published upper neighbor 34913# + 185069. This gives **gap 227,746**, merit **6.554484302521**, absent from both snapshots. The symbol # denotes the product of all primes up to the indicated bound. Both endpoints passed fresh probable-prime tests. Local checks cover the entire lower side and 220,344 of 227,745 interior integers overall. The remaining 7,401 rely on the upper search reported in [OEIS A005235](https://oeis.org/A005235). See the [candidate note](audit/candidate-227746.md) and [full endpoints](audit/prim-endpoints.txt).

## Previous direct search

The strongest [certified result](rounds/results.tsv) has gap **3,792** and merit **26.703998817**, up from 25.331303097 in our initial direct search. The catalogue lists 28.5534 for this length. Those runs checked 4,161,536,000 windows, selected 99,840,290 of them and performed 1,563,604,558 Fermat screens. We proved both endpoints and verified every intervening composite for each of the 5 results above the initial best. [Search ranges and replay instructions](rounds/README.md) are included.

## Earlier start for a listed length

We verified an earlier probable-prime pair for **gap 174,228** than the one in the [Prime Gap List Project snapshot](https://github.com/primegap-list-project/prime-gap-list/tree/a68dc29a7667f71e363991addc73060ed9e1f12d), dated 19 December 2026. It increases the merit for this particular gap by **18.576%**. The pair appears in an older published source. This work independently checks it and identifies its significance for the catalogue.

| Quantity | Value |
|---|---:|
| Lower endpoint | 10^9225 − 100299 |
| Upper endpoint | 10^9225 + 73929 |
| New merit | 8.202304497890489 |
| Listed merit | 6.917338346066967 |
| Interior integers with a proper divisor | 169,589 |
| Interior integers with a base-3 Fermat witness | 4,638 |
| Total interior integers | 174,227 |

The [source table](https://www.worldofnumbers.com/borderprp%2805000-09999%29.txt) is dated 18 December 2016. Its row 9225 has no individual attribution. The current entry is A. Renyer's 10,939-digit lower endpoint. Both numbers in the earlier pair passed GMP 6.3.0 probable-prime tests and strong tests to bases 3 and 5. The smaller endpoint has 9,225 digits. See the [review note](audit/submit-174228.md), [calculation](audit/merit.csv), [verification steps](audit/README.md) and [witness summary](audit/summary.txt).

Merit is the gap length divided by the natural logarithm of the lower prime. For a fixed gap, an earlier starting prime always raises the merit. The comparison used 130,947 entries from the SQL list and its [companion merit table](https://primegaps.cloudygo.com/merits.txt). It does not establish the first occurrence of a gap by exhaustive search. There is no new global merit record, no new maximal gap and no external submission. The highest merit listed is 42.5402 for length 14,282.

## Other leads

One further published pair, credited to Patrick De Geest and Milton L. Brown, runs from 10^15506 − 82449 to 10^15506 + 89827. That gives **gap 172,276** at merit **4.825133** versus 4.450239 in the list. We checked both endpoints to bases 2 and 3. Its interior still relies on the source search.

The [filtered table](records/outside_reverted_batch.csv) includes source line numbers and the original notes. It includes 122 absent lengths and all three improvements outside a [withdrawn batch](https://github.com/primegap-list-project/prime-gap-list/commit/d6d3341442fe1193c57adf321731d669bbbbb1b5). The [full comparison](records/REVIEW.md) additionally flags 524 absent lengths whose starts appeared in that batch. These are previously published intervals. Missing entries can reflect verification problems or unrecorded credits.

Two [OEIS tables](oeis/README.md) separately give nearest neighbors of powers of two. Matching them gave two lengths absent from both snapshots. All four endpoints passed our base-3 strong test and were free of prime factors through one billion. We verified the following counts of interior divisors. The remaining positions depend on the source searches.

| Gap | Lower and upper expressions | Interior composites checked | Remaining |
|---:|---|---:|---:|
| 249,956 | 2^262144 − 231425 and 2^262144 + 18531 | 243,299 | 6,656 |
| 353,166 | 2^524288 − 164073 and 2^524288 + 189093 | 343,560 | 9,605 |

A separate [source discrepancy](records/source_discrepancies.csv) gives another possible absent size. Alexander Weiss's [row 32303](https://www.worldofnumbers.com/borderprp%2830000-34999%29.txt) prints 275,636. Its offsets give **275,626** from 10^32303 − 22107 to 10^32303 + 253519. Both endpoints passed our strong tests to bases 2 and 3. We have not independently verified the entire interior.

## Fresh searches and rejected candidates

* We searched 294,912,000 windows along a progression with step 97#. Of these, 8,498,143 passed the sieve threshold. The strongest result we found there was a [proven gap of 2,600](runs/README.md) at merit 25.331303, below the listed 26.9530. The supplied covering routines and eight-lane Fermat screen can search further intervals.
* For 2709!, [OEIS A033932](https://oeis.org/A033932) gives a probable prime 174,457 above the factorial. We found a probable prime 15,733 below, apparently giving a missing size of 190,190. **Reject this pair.** A closer probable prime at 2709! − 9719 passed both GMP and base-3 checks. From this point up to and including the factorial, we found 9,357 proper divisors and 362 base-3 witnesses. Using the published upper search gives gap 184,176, merit 9.844396, below 12.4179 in the list. The [lower-side verification](audit/facverify.py) reproduces the coverage.
* The primorial search identified the candidate of size 227,746 described above. We screened eligible offsets near 34913# first, then checked all remaining nearer lower candidates. The [coverage summary](audit/prim-summary.txt) and [residual jobs](audit/upper-unrepeated.txt) allow follow-up.

## Independent primality proofs

All eight listed records with merit above 40 and flag D or d in this snapshot now have a local set of [replayable proofs](verify/README.md). They credit Mario Vojvoda. The largest merit in that selection is 42.091424038668 for gap 59,302. PARI validated all 16 ECPP endpoint certificates. A further 447,566 proper divisors and 12,342 strong witnesses cover all 459,908 interior integers. These proofs certify existing pairs and do not increase their merits.
