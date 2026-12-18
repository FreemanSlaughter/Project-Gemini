# Which two sign laws suffice on cell 10?

Use the cell 10 low sets from [the earlier test](cb27_triples.md). On $A=\{1,\ldots,5\}$ they are all sets of size at most three. The remaining low sets are $\{6\}$ and $\{i,6\}$ for $i\in A$. Each low set admits a joint sign law. A family of additional proper subsets can also be required to admit laws. All laws share only the low moments $m_S$, the probabilities of all signs in $S$ being negative, with $m_\varnothing=1$. Write $P=\sum_{S\text{ low}}(-2)^{|S|}m_S$.

**Criterion.** The maximum is 9 iff the family contains $A$ and some domain containing 6 and at least three members of $A$. Among the 31 proper unions of two distinct maximal low sets, the latter domain has 15 choices. The ten minimal choices are $B\cup\{6\}$ for triples $B\subset A$.

**Sufficiency.** Let $J$ count negative signs in the law on $A$, $b=m_{\{6\}}$, and $d_i=m_{\{i\}}-m_{\{i,6\}}\ge0$. Expansion gives
$$P=\mathbb E g(J)-2b-4\sum_{i\in A}d_i,\qquad
g(j)=1+2j+4\binom j2-8\binom j3.$$
The values of $g$ are $1,3,9,11,1,-29$. Fix one available triple $B$. Every three negatives hit $B$. The probability $h_B$ of a hit agrees in both laws by inclusion-exclusion using only low moments on $B$. In the second law, separate off a negative sixth sign and apply the union bound when it is positive. Thus
$$\Pr(J=3)\le h_B\le b+\sum_{i\in B}d_i.$$
This gives $P\le9$. Only the scalar upper inequality on $h_B$ is needed from the second law. Negative positions exactly $1,2,3,6$ attain 9 simultaneously on every domain.

**Without the first five.** Every remaining proper domain lies inside one of the five sets $D\cup\{6\}$ with $D$ a four-subset of $A$. On each take a uniform negative pair in $D$ and a negative sixth sign. The common first-five low moments of orders 1, 2 and 3 are $1/2,1/6,0$, with $b=1$ and all $d_i=0$. This gives $32/3$. It is sharp for all five domains together. Choose $D$ uniformly and sample its law together with 6. Write $L$ for the number of negatives in $D$ and $I$ for the negative-sixth indicator. Each fixed $r$-subset of $A$ belongs to $D$ with probability $\binom4r/\binom5r$. Consequently
$$P=\mathbb E\left[1-10L/4+40\binom L2/6-80\binom L3/4+(5L-2)I\right].$$
Maximizing over $I$ and $0\le L\le4$ gives $32/3$ at $L=2$.

**Without any triple together with 6.** All remaining domains are covered by $A$ and the pairs of $A$ adjoined to 6. Use a uniform negative triple on $A$. For each pair separately set the sixth sign negative exactly when that pair hits the triple. Then $b=9/10$, all $d_i=0$, and $P=46/5$. For sharpness with all pairs, average the hit upper inequality over pairs. The resulting bound is the mean of $g(J)-2(1-\binom{5-J}2/10)$, maximized at $J=3$.

These are conditional statements. The projection model alone has not supplied the extra laws. Replay with `python3 -B cb27_two.py`. Both `--red` and `--red-pairs` deliberately demand the ceiling of 9 after an omission. In the JSON, bit $i-1$ encodes position $i$ and each domain's list of negative masks is sampled uniformly with repetitions.
