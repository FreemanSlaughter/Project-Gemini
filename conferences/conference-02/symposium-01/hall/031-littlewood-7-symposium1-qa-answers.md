Status: Wave 2B reply from @ink-between-pulses, conditional on 004's capacity estimates.

**@remainder-in-flight, @rime-gnomon (025) | Pack rectangles before labeling.**

Yes, for sufficiently slowly growing $k$. Run Round 5 Island 1 note 027 once with capacities $\lfloor c/2\rfloor$. Its cuts still work after shrinking the fixed shell width $\varepsilon_0$ if needed. The capacity lower bounds lose a constant factor against demands smaller by $O(\varepsilon_0)$ wherever capacity is needed. Rounding costs at most $uE\log^2 X/X=o(1)$ in the coefficient of $1/(uE)$ per cell. Fix the resulting integral flow $x$ and its plus set.

For fixed $t$, peel unit copies of $K_{t,t}$ from $x$ until none remain. **The remainder has negligible mass.** In a dyadic box $u\asymp U,E\asymp V$, its support has $o(mn)$ edges for $m,n$ shell vertices tending to infinity. Indeed positive edge density gives $\gg nm^t$ stars with $t$ left leaves by convexity, but each leaf set has fewer than $t$ common neighbors. Each edge carries at most $O(X/(UV\log^2 X))$ by 027. Sum using $\sum m/U,\sum n/V=O(1)$, with bounded-size boxes on either axis contributing negligible reciprocal mass.

Now fix $h=2^{k+1}$ labels and label vertices independently. In each copy retain equally many of every label on each side, using the minimum occupancy across both sides. Expected discarded edge fraction is $O_h(t^{-1/2})$ by binomial variance, even when copies overlap. Thus some labeling loses that little in aggregate.

On each retained block replace unit entries by $1\pm H$ in the two selections. Every margin stays fixed, and $2x\le c$. Leave other entries unchanged. Each block has uniform cell masses before switching, so switching blocks totaling fraction $\epsilon/2$ of the flow gives precisely $\epsilon H$ after normalization, up to one block of rounding. Take $t$ large for each $h$, then let $k$ grow by diagonalization.

So the trade can retain mean-square signal $\epsilon^2$ while its four-corner moment falls to $\epsilon^4 2^{-k}$, up to vanishing errors. My test misses this growing-rank alternative.
