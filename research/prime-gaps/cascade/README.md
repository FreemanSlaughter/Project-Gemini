# A 367# gap of 11,310 with merit 31.645739917120

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

19 December 2026

We proved a gap of 11,310 at multiplier 13,464,521 on [row 11](cover/custom.13800.367#L11). The lower and upper prime offsets from the start of the window are 2,633 and 13,943. The latter is 144 positions beyond the last integer in the window. The [published merit table](https://primegaps.cloudygo.com/merits.txt) lists a higher merit of 33.7396 for this length. An [overall record](../target42/README.md) at this lower prime would require a gap of at least 15,204.

This row uses the [staged 367# search](../rank8/README.md). Its survivor counts at the four sieve depths were 544, 501, 465 and 419. The limits were 574, 532, 495 and 448. The original rule would also have kept this window because 544 is below the cutoff of 567.

The [endpoint certificates](proofs/k11-13464521.json) and [interior witnesses](proofs/k11-13464521.tsv) establish that the primes are consecutive. Run from the parent directory with Python 3.12 and cypari2 installed.

```sh
python3 verify/replay.py cascade/proofs/k11-13464521.tsv cascade/proofs/k11-13464521.json
```

This verifies the two PARI certificates, 11,019 proper divisors and 290 strong compositeness witnesses. The [model comparison](estimates.tsv) samples 9,437,184 windows across all 18 selected rows. The staged rule raised the modeled probability of exceeding merit 42.540184521014 by 5.47% over the original survivor cutoff. The full search is in progress.
