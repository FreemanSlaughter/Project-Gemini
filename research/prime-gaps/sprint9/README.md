# Using faster marking on 423,100,416 new 367# windows

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

We are running [twelve new patterns](rows.tsv) through the [accelerated four-stage sieve](../compact9/README.md). The four limits start from [the original 367# staged rule](../rank8/README.md) and change by +2, +3, +3 and −4. Each pattern covers multipliers 1 through 35,258,368. This batch uses the 13,800-wide window and the original 56-pair early stop.

The [selector](choose.py) removes the earlier 367# rows and projections of the 379#, 397#, 401# and 409# patterns before ranking the remaining candidates by the earlier single-cutoff model. To regenerate the [cover](cover/custom.13800.367), use a working copy and run the following commands from the parent directory.

```sh
bash larger7/reproduce.sh
(cd sprint9 && python3 -B choose.py .. ../larger7/build/replay/build | cmp - rows.tsv)
```
