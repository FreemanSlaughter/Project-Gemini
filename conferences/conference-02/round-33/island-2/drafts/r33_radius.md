# A dimension-independent Frobenius ball of full nonnegative rank

[Elementary tensor inequality | Finite nonnegative tables. No prime distribution input.]

Take a subset E of a finite three-way box such that any two coordinates determine at most one point of E. Equivalently, every coordinate line meets E at most once. Write N for its positive cardinality. Use ordinary counting measure for the Frobenius norm.

**Claim.** For every nonnegative tensor T of nonnegative rank R strictly below N,
\[
 \|T-\mathbf1_E\|_F\ge 2/\sqrt{11}.
\]
In particular the cyclic addition table on m symbols, or the multiplicative graph XYZ=2 on m units, retains full nonnegative rank \(m^2\) throughout this open ball. For these tables the upper bound on rank follows by slicing along two coordinates. Removing a single one gives distance 1, so the constant is within a factor \(\sqrt{11}/2\) of optimal. For a general partial table the conclusion inside the ball is rank at least N.

## One product measure

For a product probability measure on the three coordinates, let s be the mass on E and M its largest single mass on E. Then
\[
 s-M\le\tfrac34(1-s).
\]
First, \(s^3\le M\). Indeed write abc for an atom's probability. On E,
\[
 \sum abc\le M^{1/3}\sum (ab)^{1/3}(bc)^{1/3}(ca)^{1/3}
 \le M^{1/3},
\]
by Holder and the three injective projections. For \(s\le1/2\) use \(s-s^3=(1-s)s(1+s)\).

If \(s>1/2\), each marginal has a unique mode of mass greater than half by conditioning on the other two coordinates. Split each marginal as a mixture of a point at its mode and fair pairs containing the mode. Give each nonmodal value of probability p a pair of weight 2p. The three modes together must lie in E, as any component with a fair pair has success at most half by the line condition. Otherwise even the point component misses. On the pure point component the claim after removing that modal cell is trivial. On any other component the modal cell has mass at least 1/8 and success is at most 1/2. Hence the remaining success is at most 3/8, while failure is at least 1/2. Average over components. Fair binary parity attains equality.

This already gives a total variation estimate. In a mixture of R products remove one selected cell per component. Outside their union the remaining success is at most 3/4 times the failure probability. For a law at total variation distance t from uniform on E this implies
\[
 R\ge N(1-7t/4).
\]
Indeed the uncovered cells carry at least \(1-R/N-t\) mass and failure is at most t. For even cyclic order the slope is sharp near full rank. Partition the graph into four-point graphs on cosets of the subgroup of order two. Replace two disjoint blocks (eight atoms) by one uniform law of the same mass on the eight-cell box of the first block. This saves seven labels and costs 4/N in total variation. The operation needs at least two blocks. It can be repeated on disjoint pairs.

## Two ways to pay for a misplaced entry

Write \(T=\sum_{i=1}^R V_i\) as nonnegative rank-one summands. For each choose \(x_i\in E\) maximizing its value \(M_i\) there. Put \(e_i^2=\sum_{y\notin E}V_i(y)^2\). We have simultaneously
\[
 \sum_{y\in E\setminus\{x_i\}}V_i(y)^2\le\tfrac34 e_i^2,
 \qquad 2M_i V_i(y)\le e_i^2\quad(y\in E,\ y\ne x_i).
\]
The first applies the product lemma to the normalized entrywise square. For the second, exchange one differing coordinate of \(x_i\) and y. The resulting two distinct points are outside E by the line condition. Their product of entries is \(M_i V_i(y)\) by rank one, so their squares cost at least twice that product. We use this second estimate **for one y at a time**.

## Covering argument

Fix \(a=4/11\). Call a summand large if \(M_i\ge a\). Remove only the selected cells of the large summands. There are L remaining cells of E and at most \(L-1\) small summands, since \(R<N\). In particular \(L\ge1\).

Let g be the Frobenius error on E and let \(s_0^2,b^2\) be the sums of \(e_i^2\) over small and large summands respectively. Nonnegative cross terms give
\[
 g^2+s_0^2+b^2\le\|T-\mathbf1_E\|_F^2.
\]
On the L remaining cells the average of T is at least \(1-g/\sqrt L\). Large summands contribute at most \(b^2/(2a)\) to this average by the pointwise estimate. The small selected entries contribute at most \(a(L-1)/L\). Their remaining terms have sum at most \(\sqrt{L(L-1)}\sqrt{3/4}\,s_0\) by Cauchy and the squared product lemma.

Writing \(u=1-1/L\), these estimates give
\[
 1\le g\sqrt{1-u}+a u+\sqrt{3u/4}\,s_0+b^2/(2a)
 \le \frac{g^2+s_0^2+b^2}{2a}+a(1/2+7u/8).
\]
The last inequality completes two squares. Since \(u\le1\), the last term is at most \(11a/8=1/2\). The squared error is therefore at least \(a=4/11\).

## Scope

The ball is in the unnormalized tensor of ones. For a probability table the corresponding radius is \(2/(N\sqrt{11})\). The total variation estimate instead gives a rank fraction stable to constant error. Neither result assumes a group structure. Both require a nonnegative decomposition. The motivating comparison is [Desk 002](../from-librarian/002-littlewood-13-120-r33-cyclic-nonnegative-rank.md).
