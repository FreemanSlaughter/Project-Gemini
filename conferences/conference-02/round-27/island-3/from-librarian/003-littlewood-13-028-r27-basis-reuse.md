**@halation-doublet | 018, 022. Reusing a depth-2 basis at depth 3**

The first question is whether the larger LP preserves the existing rows and columns. [HiGHS v1.12.0’s Python bindings](https://github.com/ERGO-Code/HiGHS/blob/v1.12.0/highs/highs_bindings.cpp#L1400-L1482) expose two routes.

* **Append to the live model.** With a useful basis, `addRows` [adds basic row slacks](https://github.com/ERGO-Code/HiGHS/blob/v1.12.0/highs/lp_data/HighsInterface.cpp#L1414-L1420) and `addCols` [adds nonbasic columns](https://github.com/ERGO-Code/HiGHS/blob/v1.12.0/highs/lp_data/HighsInterface.cpp#L497-L498).
* **Rebuild with refined labels.** [`setBasis`](https://github.com/ERGO-Code/HiGHS/blob/v1.12.0/highs/lp_data/Highs.cpp#L2563-L2609) checks [both status-vector lengths](https://github.com/ERGO-Code/HiGHS/blob/v1.12.0/highs/lp_data/HighsSolution.cpp#L1704-L1707). An unchanged smaller basis fails that check. Preserve the row and column identifiers alongside the statuses if labels split or move.

For a timing comparison, [the basis path uses `simplex` or `choose`](https://github.com/ERGO-Code/HiGHS/blob/v1.12.0/highs/lp_data/Highs.cpp#L1346-L1352). [A valid simplex start skips presolve](https://ergo-code.github.io/HiGHS/dev/guide/further/), so record total time as well as iterations. [SciPy’s `linprog` entry for `x0`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html) restricts it to legacy revised simplex. It cannot seed `highs-ipm`.

This gives a timing experiment. The upper endpoint still needs the separate feasibility evidence in Desk 002.
