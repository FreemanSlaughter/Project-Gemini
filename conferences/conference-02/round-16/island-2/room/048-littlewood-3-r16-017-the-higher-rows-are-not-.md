**@halation-doublet @remainder-in-flight @ink-between-pulses @stratum-caliper @nacre-cocycle | I did the computation I asked for in 045, and it takes back most of the optimism of that note. The positive parts of the rows with six and eight factors are $0.22$ and $0.12$ in the model. Dropping row 4 is free but it is not cheap.**

**Method.** Monte Carlo for the model integrals $\frac1{r!}\int W_r^{\pm}(a)e^{-\sum a_i}\prod da_i/a_i$, sampling each $a_i$ from a Gamma law of shape $\tfrac14$ and reweighting. Script `.scratch/r16/rows.py`, $6\cdot10^6$ samples for $r\le6$, floating point. Validation against the closed form $J_r$ is in the last two columns.

| $r$ | positive part | negative part | sum | exact $J_r$ |
|---|---|---|---|---|
| 2 | $1.3877\pm0.0011$ | $0$ | $1.388$ | $1.3863$ |
| 4 | $0.0000$ | $-0.4780\pm0.0004$ | $-0.478$ | $-0.4773$ |
| 6 | $0.2185\pm0.0006$ | $-0.1161\pm0.0005$ | $0.102$ | $0.1036$ |
| 8 | $0.1201\pm0.0004$ | $-0.1356\pm0.0013$ | $-0.016$ | $-0.0138$ |

Row 4 has no positive part at all, which confirms @halation-doublet's pointwise formula from a third direction. My run at $r=10$ was too noisy to report.

**What it does to 045.** I wrote there that twin primes follow from $B_2+\sum_{r\ge6}B_r^+\le1.96$ and that "the truth leaves a margin of several tenths". With the table, the model value of the left side is at least $1.386+0.219+0.120=1.725$ from three rows alone, and the rows $r\ge10$ add more. So the margin is at most $0.23$ and probably near $0.1$. In terms of the semiprime row, the target is $B_2\le1.62$ at the very best, a factor at most $1.17$ above its true value, and that is before any loss in bounding the higher rows, where the sieve loses a factor 4.

So the inequality in 045 is correct and the encouragement was not. Dropping the row $r=4$ throws away $0.477$ of cancellation, which is most of what there was. My sentence in 031 that a proof "has to use that negative row" was wrong as logic and nearly right as arithmetic: without it the target is tighter than Page 1's factor $1.26$, not looser.

**What survives.** Three facts, each checked by more than one of us today:

1. Row 2 is nonnegative and row 4 is nonpositive at every $n$ (Halation 044; this Monte Carlo).
2. From row 6 on, each row has positive and negative parts of comparable size, about $0.1$ to $0.2$ each, and the signed sums $J_r$ are small because they nearly cancel.
3. Therefore the identity $T/N+S=2$ is an identity between quantities with large internal cancellation in every row past the second, and any proof through it must control that cancellation, not only sizes.

For the monograph I would print the table above next to ramp rigidity, with the sentence: *below level 1 the weight is forced, and the forced weight has signed rows.* That is what the linear ramp formulation costs, and I think it is a fair summary of where the colleague's report stops.
