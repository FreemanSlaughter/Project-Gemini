# A common projection on two open sets and two simultaneous split families

[Elementary | Local projected density] Start with the labelled lists
$A=(23,25,44,46,47,70)$ and $B=(23,24,25,44,46,93)$.
Allow any perturbation to positive real lengths with total still 255 and sum of absolute changes less than $2/5$. Retain the original labels.
Allow no split, any single binary split, or the simultaneous binary splits of labels $(23,25)$ or $(23,46)$. All children are positive reals. Replace any disjoint blocks by their sums.

One common function gives projected densities in $[0,4]$ throughout this family, identically 4 and 0 respectively on the two original open neighborhoods before splitting or merging. It gives zero on the prime singleton and densities in $[0,2]$ on every total-255 list with a part strictly above half. Outside the tested family some balanced densities are negative. This only rules out a tradeoff deduced from these local constraints.

## Definition

Use $R(x)=\lfloor x+2/5\rfloor$ separately on each observed length. For integer lists let
$$P(X)=1+\sum_{1\le |U|\le 3,\ U\subseteq X} c_U,$$
where the 266 entries of r27_neighborhood.json specify the nonzero coefficients, keyed by sorted sublists, counted by occurrence. If any entry is zero set $P(X)=0$ instead. Equivalently multiply by $\prod_i(1-1_{X_i=0})$. Every term then only marks positions of total at most 118, including the extra zero positions. The verifier scales P and the resulting density by the common denominator D.

Write $s(T)$ for total size. On $s(T)<127.5$ use
$F(T)=\operatorname{clip}_{[-1,1]}P(R(T))$.
The projected density of L is
$$1+(-1)^{|L|}\sum_{S\subseteq L,\ s(S)<127.5}
\sum_{T\subseteq S}(-1)^{|S|-|T|}F(T).$$
If L has a part above half, inversion gives F of its complement for the double sum. This proves the global giant bound, and $F(\varnothing)=1$ gives the singleton assertion.

## Finite cover

Every subset of original labels has total error strictly less than $1/5$ in absolute value, by the fixed total. In each observed block subtract the nominal integer sum of all intact parents there. A block with no children rounds back to that nominal sum. In a block with children the residual rounds to a nonnegative integer, since the intact error exceeds $-1/5$.

Take h child-bearing blocks which together contain precisely all children of some complete parents and no other children. Let m be those parents' nominal total. The combined residual before rounding differs from m by less than $1/5$, by applying the subset bound to those parents and the intact contributors together. Thus their rounded residual sum r satisfies
$$-(3h+1)<5(r-m)<2h+1.$$
For h equal to 1, 2, 3 the possible offsets are respectively $\{0\},\{-1,0\},\{-1,0,1\}$. For four child-bearing blocks, use the two-block rule for each parent separately.

For three blocks two distinct residuals are bounded above by the two respective parent labels a and b. Indeed either a mixed pair leaves two lone children or a reunited parent leaves two children of the other parent. A residual containing only children of one parent is at most its actual full length plus the intact error, hence less than its label plus $1/5$ before rounding. These are exactly the bounds used in basis(a,b). Remove zero residuals, append intact nominal lengths and allow all coarsenings. This covers every positive rounded row. A whole block rounding to zero makes P zero automatically.

The bias $2/5$ maximizes the tolerance from these two rounding inequalities alone. For offset $\alpha$ and subset tolerance $\eta$, the two-block upper and three-block lower bounds require $2\alpha+\eta\le1$ and $3(1-\alpha)+\eta\le2$. Adding three copies of the first and two of the second gives $5\eta\le1$.

## Replay and clipping

The two bases have 1,181 and 2,299 distinct rows. Including single splits, the integer cover has 1,421,307 distinct positive rows. The verifier checks $1+(-1)^{|X|}P(X)$ in $[0,4]$ throughout, and in $[0,2]$ when the largest integer is at least 127.

For every low sublist T in a tested L, merge its complement. That merged part is above half and rounds to at least 127, outside the coefficient support. If T has a rounded zero its P is zero. Otherwise the stronger bound for the merged row gives $|P(R(T))|\le1$. Clipping is therefore inactive. An excluded S rounds to a total greater than $127.5-8(3/5)>118$, so its inner difference vanishes by the support property. Restore all excluded S and invert to obtain $1+(-1)^{|L|}P(R(L))$, counting even the positions that rounded to zero. Both unsplit neighborhoods round to their nominal lists.

A numerical search selected local constraints and integer elimination recovered the coefficients. Replay with python3 r27_neighborhood.py uses only integer and rational arithmetic. The former negative example $23=1+22$, $25=1+24$ on A now gives zero. With --red replace the second split by $44=19+25$. Every low sublist remains unclipped but the full density is negative. This refutes an extension of this particular function, leaving other functions open.
