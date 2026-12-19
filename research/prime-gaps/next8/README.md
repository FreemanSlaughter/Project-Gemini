# Forty more 367# patterns

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

We returned to the [768 candidate designs](../larger7/README.md) and ranked them by estimated hits above merit 42.540185 per CPU second. The previous search required distinct sets of changed primes. Here we keep different residue assignments that alter the same primes. For instance, rows 2 and 3 both change the residue at 349.

The [selection script](choose.py) requires over one million positions of separation modulo 367# from all 16 previous rows, 254 catalogue starts at these sizes and other selected rows, including reflections. We also check separation from previous 359# patterns modulo 359#. It verifies every [row](cover/custom.13800.367) by directly counting coprime offsets. The first field gives this count. The remaining fields are one excluded offset per prime through 367.

Each row supplies 35,258,368 windows of 13,800 consecutive integers at multipliers starting at 1. The full design spans 1,410,334,720 distinct windows inside 517 bits. The search examines the 56 nearest surviving pairs after sieving through 16,384 and filtering by survivor count. A positive base-2 screen in those first pairs ends the trial.

[Design estimates](rows.tsv) give the row number in this file and in the original candidate pool, the anchor offset and changed primes above 7, the coprime count, the cutoff, the estimated fraction selected, the predicted number of above-record hits per window after filtering and the corresponding rate per CPU second. These are model estimates. A separate replay of actual survivors gives another estimate.

Run `bash reproduce.sh` here with Python 3, GCC and C++17 to regenerate the original pool and compare both tables. The scripts use build directories in this folder and in larger7.
