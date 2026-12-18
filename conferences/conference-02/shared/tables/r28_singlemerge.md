# Lifts below 2967/4000 suffice with mergers only on cell 10

[Elementary price certificate using R26 weights and R27 tower | Nonnegative prime-free half parity projection, low sign laws and tiny sign lifts below .74175]

Under the hypotheses of [the shared frequency test](r27_sharedfreq.md) replace the tiny-list total cutoff .75 by **.74175**. Keep the same positive cutoff on individual tiny parts. The C126 negative free excess has upper bound
$$.000737098696 < .000737206463.$$
The claim also holds asymptotically on the odd grids of [the transfer](r27_beta.md). This is an exclusion inside that projection model. It leaves a separate balanced correction open.

## Support and merger transfer

Use [the frequency proof](r27_frequency.md) with
$$c=.25825,\quad a=.24175,\quad e=.0578,\quad b=.5578,\quad
\delta=.26125,\quad q=.078256,\quad u=.435183.$$
Here $e<q<\delta(a+e)$. The loss at the tangent u including the absolute slope is below .123816, and the gain using q is above .123828. The verifier brackets each log by 18 odd terms at $(x-1)/(x+1)$ with a geometric remainder, inverting arguments below one. All comparisons are strict, so the tower can stop on an open interval about e. The deletion integral used here needs $h<m$ for positive deletion counts, which follows from $(m-h)/N\to a>0$. Consequently the common sign mean t lies in $[191/400,1]$.

Use the same normalized smooth chamber tests and the common diagonal extraction as in r27_sharedfreq. For cell 10 add the four merger types of [the positive-part bound](r28_moving.md) and all permutations of the first five labels. The map from a macro simplex to a partition simplex by sums over disjoint blocks is surjective linear on tangent spaces. Thus the induced measure is absolutely continuous. Each low sublist has the same marginal data in every partition containing those blocks. The low sign laws on those sublists with finitely many sufficiently fine insertions give positive pattern measures on the same frequency space as before, and taking conditional expectations preserves agreement. All used merged lists are proper full simplex tests at zero padding, so nonnegativity gives their integrated inequalities. On grids pass to the fixed-arity continuum limit first, then use those maps. No identification of pointwise data on exceptional fibres is needed. For each test write $P_i(t)$ for the conditional low score in chamber i. Thus
$$\int (824(P_{10})_++57P_{10})\,d\mu\le6651.$$
This requires no extra sign laws on high lists of macros.

## Charging both signs

Use W, H and M from r27_sharedfreq, in the order 0,1,2,3,4,5,9,10,11. Row 9 covers both mixed cells 8 and 9 by the same coefficients and bounds. The JSON stores H as H3 divided by 3. The coefficients $a_i,b_i$ are A,B divided by $10^8$. Set $f_{10}=.28120902$, all other f zero, and $R_i(t)=1-a_it+b_it^4$. By the unmerged padding tests at 1 and 4 and the merger bound,
$$\int P_i\,d\mu-1\le a_i+b_i-1+6651 f_i/881+
\int\max\{0,H_i(R_i-f_i),M_i(57 f_i/881-R_i)\}\,d\mu.$$
Indeed subtract $f_i(824(P_i)_++57P_i)/881$ from the residual product and pay for its integral in the constant. All constants and integrands are nonnegative. This permits the same chamber mass majorants, including for tests concentrated where the excess is positive. Normalize such tests before invoking the common-frequency construction and approximate by smooth interior tests.

For the integral take one maximum of the W-weighted sum. On each of 32 equal subintervals $[l,r]$ in $[191/400,1]$, use the five degree-four Bernstein controls
$$t\mapsto ((4-k)l+kr)/4,\qquad t^4\mapsto l^{4-k}r^k,\qquad 0\le k\le4.$$
The actual vector is a convex combination with common binomial weights. The weighted sum of maxima is convex, so the 160 control vectors suffice. In trillionths the constant rounds up to 477063727 and the peak to 259536094. The unchanged eight- and ten-part charges add $351\cdot1414+2561=498875$. The total with separate upward rounding is 737098696.

Replay `python3 -B r28_singlemerge.py` with its JSON. The weights and two-sided bounds are certified in r27_sharedfreq.py, and the merger inequality in r28_moving.py. The `--red` arm zeros the merger multiplier with all other coefficients unchanged, which fails this estimate. The `--red-rate` arm demands a gain margin of .0001. Neither failure is a witness to feasibility.
