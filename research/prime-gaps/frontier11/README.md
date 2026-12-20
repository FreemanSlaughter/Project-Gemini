# Published maximal prime gaps and completed search blocks

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

The 85th published maximal prime gap is **1,854**, from **101412319996363309069** to **101412319996363310923**. The next strict record must be at least **1,856**. Maximality requires a gap longer than every gap with an earlier lower prime. Proving the endpoints prime and every interior integer composite establishes consecutiveness. The comparison with all earlier gaps requires additional coverage.

## Sources and extent of verification

1. The [Prime Gap List](https://github.com/primegap-list-project/prime-gap-list/tree/a68dc29a7667f71e363991addc73060ed9e1f12d) identifies the 85 record starts and lengths. Its lengths match [OEIS A005250](https://oeis.org/A005250/b005250.txt). The list credits RobSmith for the 1,854 gap. The [first-occurrence table](https://pzktupel.de/RecordGaps/GAP01FO.php) names Robert Smith and Brian Kehrig and dates the discovery to 8 May 2026.
2. The [exhaustive search history](https://primegap-list-project.github.io/fully-analyzed/) reports completion through 10²⁰ on 8 May 2026. The [public search ledger](https://docs.google.com/spreadsheets/d/1y0OWkPbf8dvg6cpNqGNawhIykAlAWAtI8vqUA4KPiQ8/edit?gid=2081297818#gid=2081297818) then reports 470 consecutive completed blocks of length 10¹⁷, reaching **147000000000000000000**. The first-occurrence table, updated 13 December, gives the same bound. The next 30 blocks were reserved. The first block marked open began at 150000000000000000000. Work in progress can predate a status update.
3. The [normalized ledger](blocks.tsv) retains block boundaries in units of 10¹⁵, status, largest reported gap and all its reported lower primes. We downloaded the [source CSV](https://docs.google.com/spreadsheets/d/1y0OWkPbf8dvg6cpNqGNawhIykAlAWAtI8vqUA4KPiQ8/export?format=csv&gid=2081297818) on 20 December 2026 at 02:32 UTC. Its SHA-256 was `73b0162feb8474814a931979e1bf4ee7dc553c900d70add0d48f0a6e52027cbb`. The live sheet can change.
4. The [audit](audit.py) verifies every reported pair including 11 ties, plus all 85 published record pairs. There are 565 distinct pairs across these two sets. The audit checks the lower prime against its block boundaries and tests both endpoints and every interior integer. It uses trial division followed by strong probable-prime tests to the first twelve prime bases. These are deterministic below 318665857834031151167461 by [Sorenson and Webster](https://doi.org/10.1090/mcom/3134). The audit confirms the pairs and the continuity of the reported blocks. It relies on the original project for the completeness and maximality of each block.

## Reproduction

From this directory, run the following with Python 3.10 or newer. The default check uses the archived [SQL file](../records/allgaps.sql), the normalized ledger and the hash of the OEIS table.

```sh
python3 -B audit.py | cmp - audit.txt
```

With a copy of the CSV from the same snapshot, run `python3 -B audit.py --extract snapshot.csv | cmp - blocks.tsv` to reproduce the normalization. To compare directly with the OEIS file, run `python3 -B audit.py --oeis b005250.txt | cmp - audit.txt`. The optional inputs must match the hashes in the audit.
