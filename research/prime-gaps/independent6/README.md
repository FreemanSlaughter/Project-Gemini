# Replaying early stopping on published high-merit gaps

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

**Keep 32 pairs as a baseline and benchmark 48 on the same windows.** With the [359# alignment](../bigger5/rows.txt), 226 of 227 comparable published gaps that crossed the trial center cleared the first 32 pairs. Increasing the prefix to 48 cost one additional case before applying the sieve cutoff. The screen savings from that change look small. The cutoff had a much larger effect.

This is a retrospective test. The [frozen catalogue](../records/allgaps.sql) has 228 entries with listed merit at least 35 and lower endpoints of 130–180 digits. Of these, 201 credit S. Troisi and 197 use 337# or 353#. None use 359#. Search methods that favor central gaps and low survivor counts can strongly affect this sample. Counts here cannot establish a recovery probability for an overall record.

## Placement matters

Each lower endpoint has the form P = O − d with O = a × p# / b. We place a window of 15,200 integers at [C − 7,600, C + 7,600) with C = O + shift. The reference shift of −320 corresponds to the nominal origin at offset 7,920 in the 359# design. It is a hypothetical alignment of older searches. A case crosses C if P < C ≤ Q. One gap of 12,504 has d = 270 and misses that alignment entirely.

| Placement | Crossings | Clear 24 pairs | Clear 32 | Clear 48 |
|---|---:|---:|---:|---:|
| O − 320 | 227 | 227 | 226 | 225 |
| O | 228 | 227 | 227 | 227 |
| O + 320 | 228 | 228 | 228 | 227 |
| Every integer center pooled | 2,849,936 | 2,622,456 | 2,543,094 | 2,389,464 |

After sieving through 16,384, count surviving interior integers in (P, C) and [C, Q). Their minimum is the largest number of pairs the [stopping rule](../filter5/README.md) can check before encountering an endpoint. Every tested half-window holds at least 80 candidates. An independent base-2 Fermat replay found all 124,248 surviving interiors composite and all 456 endpoints positive. A positive screen alone does not certify a prime.

At the reference shift, gap 12,440 has just 30 clear pairs. It would also fail the cutoff with 656 survivors. The [incumbent gap of 14,282](../target42/README.md) has 295 clear pairs but 668 survivors. Only three cases satisfy the literal cutoff of 635. When pooling every crossing center, 9,270 placements pass this cutoff and all clear 48 pairs. The placements overlap heavily and weight longer gaps more.

## Comparing covers and testing five shifts

The actual 359# rows have 1,097 or 1,098 candidates after sieving through 359. To compare different covers we subtract round((n − 1,098) × r) from each final count, where n is its count through 359 and r = ∏(1 − 1/q) over primes 359 < q ≤ 16,384. This aligns expected counts under uniform residues. Variances and spatial patterns can still differ. Of 112,142 pooled positions with adjusted count ≤635, 105,104 clear 32 pairs and 100,974 clear 48.

Each of the 227 reference cases has 128 simulated controls. We keep its residues through 359 and draw one independent uniform forbidden residue for each larger sieve prime. For each draw the same residues apply across all five shifts from −640 to +640 in steps of 320. The union counts each case once if any shift passes. Cases must also clear 32 pairs at that shift. Controls measure sieve selection alone.

At adjusted cutoff 635, the source primorial makes a large difference.

| Source bound | Cases | Pass at −320 | Pass any shift | Draws | Controls at −320 | Controls any shift |
|---|---:|---:|---:|---:|---:|---:|
| Through 359 | 203 | 5 | 8 | 25,984 | 225 | 429 |
| Above 359 | 24 | 5 | 8 | 3,072 | 30 | 47 |
| Total | 227 | 10 | 16 | 29,056 | 255 | 476 |

The controls randomize extra forced residues when p > 359. That small group supplies half of the passes. The comparison through 359 is more relevant to the current search and still subject to historical selection. The five-shift strategy increases historical passes by 60% and control selections by 86.7%. It also needs a wider sieve and a way to choose which center to follow. These counts offer little evidence for changing alignment or cutoff on their own.

## Screening cost and replay

In the earlier [paired 359# runs](../aim/paired.tsv), 32 pairs reduced screens from 1,335,699 to 694,194 for the same 32,295 selections. All 14 candidates above merit 16 were retained. With independent screen successes of probability u = 2 × 32,295 / 1,335,699, the expected screen count per selection is (1 + (1 − u)^(2K)) / u. Moving from K = 32 to 48 reduces that estimate by 3.2%. Sieve time and actual screen dependence affect total speed.

Use Python 3.12 from this directory. The optional `--verify` repeats the Fermat tests using Python integers. The [cases](cases.tsv) use gap size as the catalogue key. The final two fields give adjusted count histograms as count:frequency pairs for the reference and union controls. A dash marks shifts without control data. See [all cutoffs](summary.txt) and the [stratified check](checks.txt).

```sh
python3 backtest.py ../records/allgaps.sql replay.tsv --verify | cmp - summary.txt
cmp replay.tsv cases.tsv
python3 checks.py cases.tsv ../aim/paired.tsv | cmp - checks.txt
```
