# Backwards selection against pair penalties

Let $F\ne0$ be square integrable on the ordinary positive simplex of total at most $R=1/4$ in any finite dimension k. Extend by zero to the cube of side R. For nonempty T write
$$J_T=\left\|\int F\,dt_T\right\|_2^2/\|F\|_2^2.$$
The integral runs over the entire T-box. For any ordered admissible integer shifts $h_1<\cdots<h_k$ there is a random subset S satisfying
$$\Pr(i\in S)=J_{\{i\}},\qquad
\Pr(T\subseteq S)\le4^{|T|-1}J_T,\qquad
i<j,\ i,j\in S\ \Longrightarrow\ h_j-h_i>68.$$

Thus the full single marginals and pair upper bounds as small as $4J_{ij}$ cannot force a pair through 68. In particular the direct trace in Paper 02, with multiplier $2/(1/2-v)^2\ge8$ on the squared double marginal at residual total v, leaves a factor two here. This covers arbitrary linear single rewards and nonnegative pair penalties, as well as higher penalties at the indicated prices. This construction is for each trial, including any signed superposition in this simplex. It does not give a common operator-valued coupling across distinct trials, or a statement about enlarged-support or signed prime comparisons.

## 1. Condition first

Let $P_i$ be coordinate averaging in the cube. The commuting orthogonal projections give a random active set A as in room 002. For any specified prefix of length i its probability is $\|G\|_2^2/\|F\|_2^2$, where G is obtained from F by applying $P_j$ for prefix ones and $1-P_j$ for prefix zeros. This is consistent by Pythagoras. In particular $\Pr(T\subseteq A)=R^{-|T|}J_T$.

On each positive-probability prefix the suffix coordinates of G are still supported on total at most R. In fact each projection in the prefix acts only in a removed variable. For any q later positions U,
$$\mathbb E(|A\cap U|\mid A_{\le i})=\sum_{j\in U}\frac{\|P_jG\|_2^2}{\|G\|_2^2}\le M_q.$$
Freeze all coordinates outside U, use the ordinary simplex inequality on U scaled to radius R, integrate over the frozen coordinates, and cancel R against the averaging normalization. Use $M_0=0,M_1=1$.

With $U_i=\{j>i:h_j-h_i\le68\}$ we have $|U_i|\le16$. Indeed translate the minimum to zero, halve the even differences and branch on an omitted nonzero residue modulo each odd prime through 17 whenever the current pool fills its classes. No branch in $[0,34]$ retains 18 positions. By Polymath8b Corollary 37 and monotonicity of $q\log q/(q-1)$,
$$\mathbb E(|A\cap U_i|\mid A_{\le i})\le16\log(16)/15<74/25.$$

## 2. Select in reverse

Draw A. Work from k to 1 maintaining $S\subseteq A$ and
$$\Pr(j\in S\mid A_{\le j})=R1_{j\in A}$$
for every processed j. At i, compute the conditional probability $u_i$ of $S\cap U_i=\varnothing$ **given just the active prefix through i**. The later choices have already been defined as random functions of A and auxiliary coins. By the tower property and union bound,
$$u_i\ge 1-R\mathbb E(|A\cap U_i|\mid A_{\le i})\ge13/50.$$
If i is active and the later window is clear, keep i by a fresh coin of bias $R/u_i\le25/26$. Otherwise skip i. The conditional marginal is now exact. This step only needs the average over suffixes, even if the realized active window is full.

Finally let j be the largest element of T. The event $T\subseteq A$ is measurable at the prefix through j. Thus
$$\Pr(T\subseteq S)\le \Pr(j\in S,T\subseteq A)=R\Pr(T\subseteq A)=R^{1-|T|}J_T.$$

## 3. More general criterion

The same proof works for any ordered graph of forbidden pairs, with $U_i$ its later neighbors and any $0<R\le1$ such that $R(1+M_{|U_i|})\le1$ at every i. In the shift application 18 positions fit at span 70 and $17\log(17)/16>3.01$. This only defeats the Corollary 37 certificate at 70. A stronger upper bound on $M_{17}$ would extend the conclusion.

Shared tables r24_backward.py and .json check the two tuple thresholds and bound logs by the first 12 odd powers of the artanh expansion after binary reduction, adding a geometric upper tail. A separate six-bit dependent example verifies all 126 conditional probabilities, even with an all-active atom of mass 1/64.
