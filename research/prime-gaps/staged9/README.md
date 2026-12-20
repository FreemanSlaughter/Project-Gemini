# Staged prime-gap search at 367# and beyond

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

The [367# selector](choose.py) returns to the [pool of 768 designs](../larger7/README.md) and removes previous patterns. It retains 56 [fresh rows](rows.tsv) for a four-stage sieve at depths 16,384, 32,768, 65,536 and 196,607. Each [cover row](cover/custom.13800.367) permits 35,258,368 multipliers in complete blocks of 16,384 while keeping the input below 2⁵¹⁷. Together these rows cover 1,974,468,608 windows.

For the original cutoff c in the table we use c + 7 at the first depth. At the next three depths we multiply c by 534/569, 497/569 and 450/569, rounding to the nearest integer each time. This is the [previous staged method](../cascade/README.md). The selection estimates in rows.tsv use the earlier single cutoff.

Our [379#](../transfer379/README.md), [397#](../higher397/README.md) and [401#](../adapt401/README.md) experiments test how to transfer the stages to larger primorials. A [separate trial](../slack9/README.md) considers whether to admit more windows at the third depth. These results are model and timing comparisons. Full production scans are in progress.

Run from the parent directory with GCC and Python 3 to regenerate the 367# patterns on a working copy.

```sh
bash larger7/reproduce.sh
(cd staged9 && python3 -B choose.py .. ../larger7/build/replay/build | cmp - rows.tsv)
```
