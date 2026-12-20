# Using faster marking on 423,100,416 new 367# windows

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

We ran [twelve new patterns](rows.tsv) through the [accelerated four-stage sieve](../compact9/README.md). The four limits start from [the original 367# staged rule](../rank8/README.md) and change by +2, +3, +3 and −4. Each pattern covers multipliers 1 through 35,258,368. This batch uses the 13,800-wide window and the original 56-pair early stop.

The strongest result was **gap 9,768 at merit 27.388942067450** on f11 at multiplier 6,336,094. The [endpoint certificates](proofs/f11-6336094.json) and [interior witnesses](proofs/f11-6336094.tsv) establish that these primes are consecutive. An overall win here needed a gap of at least 15,172. The previous merit for this length was 32.027384429110.

The [summary](summary.tsv) counts 3,790,180 selected windows and 62,601,777 base-2 tests. We proved [all 13 retained pairs](results.tsv). Of these, 7 would have missed the original single cutoff. The [full report](../staged9/README.md) combines this batch with the other five groups.

The [selector](choose.py) removes the earlier 367# rows and projections of the 379#, 397#, 401# and 409# patterns before ranking the remaining candidates by the earlier single-cutoff model. To regenerate the [cover](cover/custom.13800.367), use a working copy and run the following commands from the parent directory.

```sh
bash larger7/reproduce.sh
(cd sprint9 && python3 -B choose.py .. ../larger7/build/replay/build | cmp - rows.tsv)
```

Use Python 3.12 and [cypari2](../verify/requirements.txt) to verify the results from the parent directory.

```sh
python3 -B sprint9/run.py audit_runs
python3 -B sprint9/run.py checks | cmp - sprint9/stages.tsv
python3 -B sprint9/run.py prefixes | cmp - sprint9/prefixes.tsv
python3 -B sprint9/run.py targets | cmp - sprint9/targets.tsv
for task in summary compare calibration
do
    python3 -B sprint9/run.py summary "$task" | cmp - "sprint9/$task.tsv"
done
python3 -B window7/separate.py expansion frontier cascade staged9 sprint9 | cmp - sprint9/separation.txt
```

These commands require GCC, GMP and the [vectorized search instructions](../highengine/README.md). The comparison uses the accelerated screen and the original marking implementation with GMP. The two models use the original marking implementation at the new cutoffs.

```sh
python3 -B sprint9/run.py compare | cmp - sprint9/build-check.txt
python3 -B sprint9/run.py estimate | cmp - sprint9/estimates.tsv
python3 -B sprint9/run.py forecast | cmp - sprint9/forecast.tsv
```

For a full repeat, run `python3 -B sprint9/run.py scan` on a working copy. This replaces the search logs. Build the checker with `make -C verify`, then run `python3 -B sprint9/run.py audit_runs --generate` to regenerate the proof tables.
