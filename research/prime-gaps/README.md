# Four improved prime gaps and a personal best of 34.305851

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

Updated 20 December 2026

Our searches found four pairs of consecutive primes that start earlier than the corresponding entries in the [Prime Gap List snapshot](https://github.com/primegap-list-project/prime-gap-list/tree/a68dc29a7667f71e363991addc73060ed9e1f12d). Each improves the published merit for its length. Among these four improvements, gap 4,266 has the highest merit. Our [highest merit across all searches](expansion/README.md) is **34.305850937076** for a separate gap of 12,246. That gap falls below the listed merit for its length.

| Gap and proof | Listed credit | Listed merit | New merit | Increase |
|---|---|---:|---:|---:|
| [2,818](record-2818/README.md) | Spielaur, 2015 | 26.658822914313 | **27.231342222589** | **2.147579%** |
| [4,266](record-4266/README.md) | Dana Jacobsen, 2017 | 28.762741390475 | **30.188030432268** | **4.955331%** |
| [3,844](record-3844/README.md) | Dana Jacobsen, 2017 | 26.777746605777 | **27.153969354226** | **1.404983%** |
| [2,894](record-2894/README.md) | Craig Loizides, 2021 | 26.256144222689 | **27.998533012438** | **6.636118%** |

Merit equals the gap divided by the natural logarithm of the lower prime. We proved all eight endpoints prime and checked all 13,818 intervening integers for compositeness. The search does not establish first occurrences, maximal gaps or a global merit record.

**Publication update.** The [Prime Gap List accepted 2,894](https://github.com/primegap-list-project/prime-gap-list/commit/8f7d3d0fd608a336227032332ebc05b97083b51c) under `FreemanS` at 19:43 UTC on 19 December 2026. The [updated CloudyGo form](disclosure/README.md) includes 2,818, 3,844 and 4,266. Omit any lines already submitted or under review.

## Verify the results

Run this command from this directory using Python 3.11 or newer. The checker requires no third-party packages or network connection.

```sh
python3 -I check_records.py
```

Each proof checks the two endpoints by Lucas certificates and every odd interior integer by a base-2 Fermat test. The [first two discoveries](campaign/results.tsv), [third discovery](pursuit/results.tsv) and [fourth discovery](expansion/results.tsv) also have separate PARI ECPP certificates, proper divisors and strong witnesses.

## Search for the next maximal prime gap

We [extended the search by 20 trillion integers](maximal12/README.md) through the prime 147000024000000000041. **No gap exceeded 1,854** across the combined 24 trillion integers from the reported boundary. The [optimized prime-chain scanner](fast12/README.md) increased throughput by 83.83% on a matched 100-billion-integer run. A [two-vector follow-up](lanes12/README.md) showed no reliable further improvement. The [largest example recovered by inspecting short steps](maximal12/proofs/147000021868245776333.json) was 1,058. This secondary check does not establish the interval maximum.

We [searched four trillion consecutive integers](maximal11/README.md) from 147,000,000,000,000,000,000, the [published coverage boundary](frontier11/README.md). No gap exceeded the existing maximum of 1,854. In the first two trillion integers the exact largest gap was 966, occurring twice. The second half was checked for gaps above 1,854. The [prime-chain method](speed11/README.md) and [portable endpoint proofs](check11/README.md) accompany the results.

## Latest search for the overall record

The [accelerated searches](accelerated10/README.md) covered **4,480,303,104 distinct windows**, including six pilots. Across 156 production rows we proved 166 pairs. The strongest was [gap 11,926 at merit 29.915947839257](accelerated10/proofs/c15-8116400.json) on 409#. It needed a gap of 16,960 to beat the overall record. No listed record changed. A [combined scanner](fusion10/README.md) increased throughput by 9.36% on matched short runs from 409# to 439#. Other trials tested [409# pattern selection](select10/README.md) and [larger wheels through 509#](broad10/README.md).

## Earlier four-stage search

The [four-stage search](staged9/README.md) covered **4,472,635,392 production windows** and certified 138 pairs. The best was **gap 10,230 at merit 28.911532032571**. No overall or fixed-length record changed. The staged limits admitted 25 results above merit 24 excluded by the original cutoff. A separate [409# pilot](lift9/README.md) added 19,267,584 distinct windows. With unchanged thresholds, [faster marking](compact9/README.md) increased throughput by 10.34% at 367# and [7.40% at 401#](boost9/README.md) on matched samples.

## First production test of the staged sieve

The [367#, 379# and 401# search](frontier/README.md) covered **4,019,978,240 fresh windows**. We certified 114 pairs. The highest merit in this batch was **31.645739917120** for gap **11,310**. No overall or fixed-length record changed. The [staged 367# search](cascade/README.md) found five certified pairs that the previous survivor cutoff would have excluded. Separate [577# and 977# pilots](peak8/README.md) covered 9,043,968 windows and proved a gap of 16,660 at merit 17.478677988990.

## Gap 2,818 and the first 367# results

The [four-primorial search](expansion/README.md) examined 9,640,869,888 more windows and certified 88 pairs. Its highest merit was **34.305850937076** for gap 12,246. Gap 2,818 improved from 26.658822914313 to **27.231342222589**. We also tried [367#](larger7/README.md), [recombined historical patterns](cross7/README.md) and [ranking windows by possible gap endpoints](window7/README.md). The latter pilot added 4,194,304 distinct windows.

## Early stopping on 359#

The [359# early stopping search](early359/README.md) tested 3,080,192,000 additional windows. We proved 30 pairs, led by a gap of **10,136** at merit **28.684133967494**. At this lower prime we needed 15,034 to beat the overall record. A [second sieve](cheap6/README.md) eliminated 41,432,430 base-2 tests across eight runs. The [matched trials](early359/depths.tsv) compared eight early stopping depths on the same 20,971,520 windows.

## First 359# results

The [next 20 runs](aim/README.md) searched 7,536,640,000 windows and performed 1,973,405,184 base-2 screens. We certified 33 pairs. The highest merit in this batch was **27.060941292984** for a gap of 8,862. A [paired comparison](aim/paired.tsv) found that early stopping used 48.1% fewer screens and kept 36 of 39 candidates above merit 16 in the calibration sample. A [larger pilot](bigger5/README.md) found a proved gap of 14,770 with merit 11.899253529195. The overall record stands.

## First search targeting the overall record

The [18 new runs](pursuit/README.md) examined 8,257,536,000 windows. A new 4,450-offset pattern produced the [3,844 improvement](record-3844/README.md). A separate [three-window pilot](othermerit/README.md) covered 70,647,808 distinct centers. The highest merit in the [130,947-entry snapshot](target42/README.md) belongs to Seth Troisi, whose 14,282 gap has merit **42.540184521014**. We verified the ranking, proved both endpoints prime and checked all 14,281 interior composites. Our searches did not exceed this overall record.

## Earlier direct search over 12.03 billion windows

The [23 search runs](campaign/counts.tsv) examined 12,026,511,360 windows and selected 258,425,323 for 3,806,557,176 base-2 screens. We certified 36 pairs, including the best from each run. Two beat the listed starting primes. Both the original and optimized search programs [reproduced all 23 winning blocks](campaign/build-check.txt).

## Independent proofs for three previously reported improvements

[Full proofs and sources](fleet/README.md) confirm three earlier starts reported by **Dejan Benko’s GapMiner V2 fleet**. Among these three, the largest gain in merit is for **19,966**, from **28.581365446097** to **28.982372263168**. The other two are **18,834** at **27.864156234382** and **17,924** at **26.500029304835**. Six endpoint certificates and 56,721 checked interior composites establish all three pairs. These results beat the 19 December 2026 catalogue entries for their lengths. Benko published the improvements on 6 December.

## Verification of Peter Kaiser's 220,224 gap

Peter Kaiser's 2013 pair runs from **10^13878 − 22767** to **10^13878 + 197457**. It raises the listed merit from **5.480459001102** to **6.891631934188**, an increase of **25.749174%** for this length. Both endpoints passed GMP and 16 strong probable-prime tests each. We checked all 220,223 interior integers using 214,394 proper divisors and 5,829 Fermat witnesses. See the [calculations and replay instructions](gap220224/README.md), [decimal endpoints](gap220224/primes.txt) and [source review](gap220224/SOURCES.md).

## Primorial candidate

**New catalogue candidate.** We found a lower probable prime at 34913# − 42677 and paired it with the published upper neighbor 34913# + 185069. This gives **gap 227,746**, merit **6.554484302521**, absent from both snapshots. The symbol # denotes the product of all primes up to the indicated bound. Both endpoints passed fresh probable-prime tests. Local checks cover the entire lower side and 220,344 of 227,745 interior integers overall. The remaining 7,401 rely on the upper search reported in [OEIS A005235](https://oeis.org/A005235). See the [candidate note](audit/candidate-227746.md) and [full endpoints](audit/prim-endpoints.txt).

## Previous direct search

The previous campaign’s best [certified result](rounds/results.tsv) had gap **3,792** and merit **26.703998817**, up from 25.331303097 in our initial direct search. The catalogue lists 28.5534 for this length. Those runs checked 4,161,536,000 windows, selected 99,840,290 of them and performed 1,563,604,558 Fermat screens. We proved both endpoints and verified every intervening composite for each of the 5 results above the initial best. [Search ranges and replay instructions](rounds/README.md) are included.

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

Merit is the gap length divided by the natural logarithm of the lower prime. For a fixed gap, an earlier starting prime always raises the merit. The comparison used 130,947 entries from the SQL list and its [companion merit table](https://primegaps.cloudygo.com/merits.txt). It does not establish the first occurrence of a gap by exhaustive search. There is no new global merit record or new maximal gap. The 174,228 pair has not been submitted by this project. The highest merit listed is 42.5402 for length 14,282.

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
