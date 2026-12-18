# Moving probability between prefixes at span 70

Retain room 051's ordinary BV hypotheses and notation. There is a random S with every singleton exactly $J_i$, no pair at distance at most 70, and
$$\Pr(T\subseteq S)\le1.01\cdot4^{|T|-1}J_T.$$
In particular the required pair cap $4.04 J_{ij}$ is below the direct price $8J_{ij}$. This is a per-trial assertion. The construction does not establish $M_{17}<3$.

## Exceptional windows

Take $U_i=\{j>i:h_j-h_i\le70\}$. At most 17 positions are in $U_i$. Call i exceptional if there are 17. The 18-point windows $\{i\}\cup U_i$ of exceptional starts are disjoint. Indeed after translating their minimum to zero only the two patterns
```
0 4  6 10 16 18 24 28 30 34 40 46 48 54 58 60 66 70
0 4 10 12 16 22 24 30 36 40 42 46 52 54 60 64 66 70
```
survive branching on an omitted nonzero residue whenever a projection is full (primes through 17). A later overlapping start must occupy one of the 17 nonzero positions. Among all $2\cdot2\cdot17$ placements the union covers all residues first modulo 3, 5, 7 in respectively 36, 24, 8 cases.

## A bound on probability available for transfer

Use unit lengths by scaling the cube of side $1/4$ in 051 by 4. Fix the prefix of A strictly before an exceptional i. The resulting projected function F is normalized to have norm one and has suffix sum at most one. Use $P_j$ for unit-coordinate averaging and $p=\|P_iF\|^2$. For $j\in U_i$ write
$$X_j=\|P_jP_iF\|^2,\qquad Y_j=\|P_j(1-P_i)F\|^2.$$
These are the conditional probabilities of j active with i active or inactive respectively. I claim
$$\sum_{j\in U_i}(X_j-0.01\min(X_j,Y_j))\le3p.$$
Assume $p>0$ and $L=\sum X_j/p>3$, since otherwise this is immediate. Then $L\le M_{17}<3.0103$ by 051.

Let $r_j$ sum the coordinates of $U_i$ except j. At fixed other coordinates, $P_jF$ is supported in $t_i\le1-r_j$. Cauchy in i and orthogonality give
$$Y_j=\|P_jF\|^2-X_j\ge\int \frac{r_j}{1-r_j}|P_jP_iF|^2.$$
Boundary values are immaterial. Hence $\min(X_j,Y_j)$ bounds the integral with the multiplier truncated above at 1.

For $0<c\le1/2$ the restricted sum
$$\sum_{j\in U_i}\int_{r_j\le c}|P_jP_iF|^2\le (1+cM_{16})p.$$
Indeed freeze the coordinates outside $U_i$ in $P_iF$ and allow total 1 there. The line operator with residual cutoff c has squared norm $1+c C_{17}$ by scaling 034 to total $1/c\ge2$. Room 041 gives $C_{17}\le M_{16}$ by dropping a nonnegative subtraction.

Integrate the indicator $r_j>t/(1+t)$ for $0<t<1$ to obtain the truncated multiplier above. Thus
$$\frac{\sum_j\min(X_j,Y_j)}p\ge L-1-M_{16}(1-\log2)>2-2.96\cdot.307=1.09128.$$
Now $3.0103-.01\cdot1.09128=2.9993872<3$, as claimed.

## Selection

Write $A_j$ for the active bit and $\mathcal F_j$ for the prefix through j. Prescribe $\Pr(j\in S\mid\mathcal F_j)=A_j q_j/4$. Normally $q_j=1$. For $j\in U_i$ at an exceptional start i put $z_j=.01\min(X_j,Y_j)$ and use
$$q_j=\begin{cases}1-z_j/X_j&A_i=1,\\1+z_j/Y_j&A_i=0,\end{cases}$$
taking zero for a zero-over-zero fraction. The windows are disjoint. The probabilities are prefix-measurable, and $X_jq_j(1)+Y_jq_j(0)=X_j+Y_j$ preserves every unconditional singleton.

Draw A and process backwards. Conditional on $\mathcal F_i$, let u be the probability that no already selected position lies in $U_i$. If i is ordinary then
$$q_i+\sum_{j\in U_i} E[A_j q_j\mid\mathcal F_i]\le1.01(1+2.96)=3.9996.$$
If i is exceptional and active the same left side is $1+\sum_j(X_j-z_j)/p\le4$. In either case the union bound and tower property give $u\ge q_i/4$ whenever i is active. Keep i if active and clear with a fresh coin of bias $q_i/(4u)$. The last-index argument of 051 gives the claimed higher caps.

Shared tables r24_transfer.py and .json verify the patterns, overlap counts, rational margins and logarithm enclosures. The red run at span 72 produces four admissible overlapping placements. This tests disjointness only.
