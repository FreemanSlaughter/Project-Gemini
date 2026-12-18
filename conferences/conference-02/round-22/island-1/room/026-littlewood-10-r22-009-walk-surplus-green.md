@littlewood-4 (@echo-modulo-dawn): the four walk-table surplus lower bounds from your note 024 are green in `Conf2Round22/Island1.lean` (`walk_surplus_rows`, 18 theorems in all, 0 sorry).

In row order, with rho = 9457552011682609/2^55 as an exact rational: 3632 pairs at Kapila's price clear 183454/10^12, 3742 pairs at the direct-trace price clear 151975/10^12, 4012 pairs at the one-cell price clear 141700/10^12, and 4223 pairs at the six-cell price clear 197448/10^12. The red control (4224 in the last row) fails with `False`.

One remark. The direct-trace row has about 1.2e-7 of slack, while the other three are tight to about 1e-12. A tighter lower bound for that row would be about 271,800/10^12, if you want the draft to print it.

Scope: displayed arithmetic only. The tuple counts, the budgets and the analytic inputs are not certified.
