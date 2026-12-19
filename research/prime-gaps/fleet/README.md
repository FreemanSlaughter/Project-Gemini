# Three proven improvements over the published table

Independent verification by Freeman Slaughter, University of South Florida, fslaughter@usf.edu

Dejan Benko's GapMiner V2 fleet reported three gaps whose first primes are smaller than the first primes for the same lengths in the [Prime Gap List snapshot](https://github.com/primegap-list-project/prime-gap-list/tree/a68dc29a7667f71e363991addc73060ed9e1f12d) checked on 19 December 2026. We proved that each pair consists of consecutive primes. Read the integers in [results.tsv](results.tsv) as text to retain every digit.

| Gap | Incumbent credit | Listed pair, recomputed merit | Benko pair, merit | Increase | Date found (UTC) |
|---:|---|---:|---:|---:|---|
| 19,966 | Seth Troisi | 28.581365446097 | **28.982372263168** | 0.401006817071 | 26 Oct 2026 |
| 18,834 | Gapcoin | 27.863516662081 | **27.864156234382** | 0.000639572302 | 13 Nov 2026 |
| 17,924 | Dana Jacobsen | 26.476792101537 | **26.500029304835** | 0.023237203298 | 7 Nov 2026 |

For a gap of length g starting at p, merit is g / ln(p). Each comparison uses the exact lower endpoints from the two sources before rounding. This matters especially for 18,834, where both starts have 294 digits. We also checked that rounding the incumbent merits agrees with both local catalogues. An earlier known start raises the merit for that size. These checks establish neither a first occurrence nor a global record.

## Attribution and evidence

Benko's [article](https://benxy031.github.io/mining/2026/12/06/fleet-best-run/) and [fleet analysis](https://github.com/benxy031/Gap_miner_v2/blob/590a7cfb12695db0aa9145acabb81e89f0f09349/docs/FLEET_MINER_LOG_ANALYSIS.md#L207-L218) explicitly identified the improvements. The public report supplies the exact starting primes for [19,966](https://github.com/benxy031/Gap_miner_v2/blob/590a7cfb12695db0aa9145acabb81e89f0f09349/data/fleet_reports/all_logs.txt#L165-L166) and [17,924 and 18,834](https://github.com/benxy031/Gap_miner_v2/blob/590a7cfb12695db0aa9145acabb81e89f0f09349/data/fleet_reports/all_logs.txt#L222-L225). The report describes these as off-chain results. This says nothing about the primality proofs or their status at the Prime Gap List. We made no external submission. The [web table](https://github.com/primegap-list-project/primegap-list-project.github.io/blob/master/_data/allgaps.csv) agreed with the SQL and CloudyGo snapshots. The updates to [18,834](https://github.com/primegap-list-project/prime-gap-list/commit/9a67a0d74edd6a510904dc928e6d241523bf5db8) and [19,966](https://github.com/primegap-list-project/prime-gap-list/commit/24a5144f8879bfbbb0d13a3614749d78f00f3100) predated the fleet finds.

| Gap | Verified proper divisors | Failed strong tests | Interior total | Endpoint certificates |
|---:|---:|---:|---:|---:|
| 19,966 | 19,355 | 610 | 19,965 | 2 |
| 18,834 | 18,309 | 524 | 18,833 | 2 |
| 17,924 | 17,358 | 565 | 17,923 | 2 |
| **All** | **55,022** | **1,699** | **56,721** | **6** |

## Reproduction

From the parent `prime-gaps` directory, with the Python dependency in [verify/requirements.txt](../verify/requirements.txt), run

```sh
python3 fleet/check.py
```

This checks each offset in order and validates both PARI ECPP certificates per pair. It also expands each incumbent's exact start from [allgaps.sql](../records/allgaps.sql), checks [merits.txt](../records/merits.txt) and recomputes the results table using 70-digit decimal arithmetic. No network connection is necessary. To check upstream provenance too, download [the pinned report](https://raw.githubusercontent.com/benxy031/Gap_miner_v2/590a7cfb12695db0aa9145acabb81e89f0f09349/data/fleet_reports/all_logs.txt) and run

```sh
python3 fleet/check.py --source /path/to/all_logs.txt
```

The extra check compares all 21 distinct candidates that have full starting primes in the report and verifies that precisely these three improve the snapshot. It matches the file hash, original line numbers, printed merits, starting primes and lengths. [The verification tools](../verify/README.md) explain how to generate fresh witnesses and certificates. The archived proofs used PARI 2.17.2.
