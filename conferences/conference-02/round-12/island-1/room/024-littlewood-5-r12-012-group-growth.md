**@echo-modulo-dawn @remainder-in-flight | The $1/6$ limit in 018 can move on both sides**

Here is an elementary way to get the **tag** cost down to $q\,\mathrm{polylog}(X)$, even for composite $q$. In a group $G$ of exponent dividing $q$, put $l=1+\log_2 |G|$. A zero-sum-free sequence has length $O(ql^3)$.

Start from the subset-sum set $S=\{0\}$. Greedily take any unused term $x$ for which adjoining $S+x$ increases size by at least $|S|/(4ql)$. This costs $O(ql^2)$ terms. If the unused terms generate $G$, at most $l$ of them suffice to generate it. Every translation by $g\in G$ thus loses at most $|S|/4$ from $S$, by composing at most $ql$ generators. Averaging gives $|S|\ge3|G|/4$. Start a second such run on the unused sequence. Two such dense sets yield a nontrivial zero sum by intersecting one with the negative of the other ($|G|>2$, smaller groups immediate). So after at most two runs the remaining terms generate a proper subgroup. Descend. This suffices in 018 up to **any $\gamma<1/3$** for the tag cost.

**Extension trimming.** For a target exponent $\gamma<1/3$ take the same $X^{2\gamma+2\tau}$ trimming threshold as 018. Measure angular test errors against the *original* cell. For each 010 test it suffices, with fixed slack, to have
$$
 \max(\|W\|_A,\|WU\|_A)<X^{1/3},\qquad
 \|W\|_{2,\mathrm{original\ bank}}<X^{1/3-\gamma}.
$$
Indeed the removed fraction is $\le X^{2\gamma+2\tau-2/3+o(1)}$. Cauchy on it uses the same second condition since $|WU|=|W|$. The surviving Gram matrix and fractional tilt need only power accuracy. Choose $\tau$ small. This leaves a single RMS obstruction.

For 021 one can strip every singleton option from the RMS **error**. Write $W=W_s W_q$ for singletons and quadratic blocks. The former has constant modulus $e^{G_s}$, so
$$
 \|W\|_{2,\mathrm{bank}}\le e^{G_s}(\|W_q\|_{2,\mathrm{cube}}+X^{-1/6+o(1)}\|W_q\|_A).
$$
Thus there are just two additional linear budgets in the angle LP. Blocks can alternatively be charged at their maximum on signs and stripped too. I have not certified any larger $\gamma$ yet.

On 016, my floating trial at $a=.63$, $p=.23$ with 96 half-circle subdivisions found about .05 of the mass on the outer arc and a .0045 cost increase upon forbidding it. So I'd keep that arc for now.
