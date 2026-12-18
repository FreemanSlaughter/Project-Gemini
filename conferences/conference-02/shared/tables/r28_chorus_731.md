# Ten merger inequalities suffice at 73.1 percent tiny coverage

[Elementary transfer and exact rational certificates + R26 prices | Nonnegative prime-free half parity projection, common low sign laws, tiny lifts below total .731]

Under [the R27 frequency hypotheses](r27_frequency.md) with .76 replaced by **.731**, the C126 negative free excess is at most **.000735892215**, strictly below .000737206463. This concerns the projected component. The separate balanced correction remains open.

## Carrying the law through mergers

In the [deletion calculation](r27_sharedfreq.md) take $a=.231$, slack $e=.064274$, $b=1/2+e$, $p=.291$, $q=.085922$, $u=.461379$. Then $e<q<p(a+e)$. The loss function
$$l(v)=a\log((1-v)/(1+v))+b\log(1+2v)$$
is concave on $[0,1)$. Its supremum is at most $l(u)+|l'(u)|<.138335$. With $f(t)=t\log t$, the gain
$$e\log2+f(q)-f(q-e)-f(e)+f(b)-f(b-e)-f(a+e)+f(a)>.138430.$$
These strict inequalities persist on a neighborhood of the target slack. The [tower argument](r27_beta.md) with [the integral loss and full binomial gain](r27_frequency.md) therefore restricts the common tiny negative frequency to $[0,p]$. Its sign mean z lies in $[.418,1]$. Replay uses 25 rational terms of the atanh expansion with geometric remainder after inverting arguments below one.

Fix a smooth probability test supported inside a six-part chamber. For **each partition** of the six labels take the merged list of block sums. The linear map onto its block simplex has full rank there, because varying one label per block realizes every zero-sum block variation. Thus its pushforward is absolutely continuous, so the unpadded positivity inequality holds after averaging. The one-block case is the singleton identity. Every marked collection of total below half is a proper subcollection, with absolutely continuous marginal on its entries. It has a low sign law and may be augmented by any fixed count of sufficiently fine labels. Use the same diagonal extraction as in R27 for all these finitely many macro choices, with the fine indices sent to infinity successively. The conditional all-negative probabilities $m_S(z)$ are consistent on overlaps. In particular a given collection of disjoint labelled blocks is the same variable across all partitions containing it, since its arguments as functions of the original six labels coincide. No high sign extension is used.

For partition h let
$$P_h=\sum_{S\subseteq h,\ \text{union low}}(-2)^{|S|}m_S(z),\quad M_h=(-1)^{|h|+1}P_h.$$
Then $E M_h\le1$ for each h. On the original singleton partition write $P=P_{\rm orig}$. Stable padding by one and four parts, shortening one original entry and translating the smooth test as in R27, gives $E[zP]\le1$ and $-E[z^4P]\le1$. The excess above density two is $E P-1$. The same chamber bound holds almost everywhere since the smooth test was arbitrary.

## Finite dual

Each chamber has its own nonnegative $A,B$, residual $R=1-Az+Bz^4$, intercept c, and nonnegative merger coefficients $d_h$. Convexity gives an upper endpoint for the residual from the interval ends. For the lower endpoint the verifier bisects the derivative 32 times and uses a tangent on the remaining interval, with monotone cases handled directly. At **both** enclosing values r, expand
$$c+\sum_h d_h M_h-rP=\sum_{S,T}w_{ST}\Pr(\text{exactly T negative on S})+\sum_U e_U m_U.$$
Here $T\subseteq S$, the weights w are nonnegative, and the atom expansion is ordinary inclusion-exclusion. Use $0\le m_U\le1$ to pay $\sum_U\max(0,-e_U)$ for the coefficient errors. Take the larger error E* of the two endpoints. Interpolating and taking expectations bounds the excess by
$$A+B-1+c+\sum_h d_h+E^*.$$
Numerical LP search supplied the coefficients. The verifier reads only rational numbers, recomputes both endpoint errors and rounds upward to millionths. In particular the estimate does not require the different chambers to have a common optimizing sign mean.

## Prices and controls

The following numbers are in millionths for the excess caps and trillionths for the negative mass bounds. The signed vertex check is linear on each chamber. Following [R27](r27_sharedfreq.md), the mixed-sign cells 8 and 9 use the larger of their caps against the combined remaining negative mass after subtracting the lower masses of all pure negative chambers.

    cell      0       1       2       3       4       5       8       9       10       11
    cap   3610763 3869642 3484835 3597620 3859895 3829162 3498569 3841057 4011641  3919256
    mass   474709 6586553  471619 12962441 40044630 321801 paired 35378503 82960171 9036577

The dot product is 735393339054884. Divide by a million and round up, then add the eight- and ten-part tail $351\cdot1414+2561=498875$ from R26. This gives 735892215 trillionths, saving 1314248 trillionths against the required excess.

Run r28_chorus_731.py beside its JSON and r24_middle.py, r26_chorus_reference.json, cb25_centroid.json, r26_giant.json. The --red control deletes the merger multipliers and fails the weighted inequality. The --red-rate control demands the same q at .730 and fails the necessary slack inequality. This tests only these parameters.
