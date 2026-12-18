# Two masses give exact slope and sharp additive term

[Elementary integer packing | Strict capacity, at most two distinct positive masses, sum of slot maxima]

Suppose the labels fit in $g$ slots. For **every** minimum-cost packing let $d$ count its slots and $h$ its slots containing both masses. Then
$$
 6d\le7g+4,\qquad d+h/34\le7g/6+3/2.
$$
The slope and the 4 in the first inequality are independently sharp. Thus a family with $d/g\to7/6$ and $g\to\infty$ has $h/g\to0$. This includes mixed slots for which copies of the peak would not fit. The [general bound](r32_echo_six.md) for unrestricted lists remains 6/5 asymptotically. No arithmetic input is involved.

## Residual capacity

The single-mass case is immediate. Scale the light mass to 1, let $x>1$ be the heavy mass and let $C$ be the strict capacity. Write $k,j$ for the maximum numbers of light and heavy labels separately in a slot. For $0\le a\le j$, put
$$
 b_a=\lceil C-ax\rceil-1,\qquad q_a=k-b_a,\qquad
 \delta_a=a q_j/j-q_a.
$$
Thus $b_a$ is the maximum light count with $a$ heavies. Write $C=k+z$ with $0<z\le1$. Then $q_a=\lfloor ax-z\rfloor+1$, so $a\le q_a\le k$ and $q_a=a$ exactly when $a(x-1)<z$. Equality therefore persists at smaller indices. Also $-1<\delta_a<1$ since $q_a-ax\in(-z,1-z]$ and $0\le a/j\le1$. The inequality is strict at both ends, with $\delta_0=\delta_j=0$.

Write $n$ for total heavy count. A packing with $t$ heavy-containing slots costs $d+(x-1)t$. If $j=k$ we can pack by cardinality, heavy labels first, minimizing both counts. If $j=1$ the heavy slot count is fixed. In either case $d\le g$, so assume $2\le j<k$.

Put $D=\max_a\delta_a$. There are only two possibilities.

1. $D\le2k/15$.
2. $3\le k\le5$, $j=k-1$, $q_j=k$ and $q_a=a$ for $a<j$. Then $\delta_a=a/j$ for $a<j$ and $D=(j-1)/j\le k/6$.

Indeed $D\le(j-1)/j$ by integrality, so $k\ge7$ gives the first case by $(k-2)/(k-1)\le2k/15$. For $k\le6$ and $j\le k-2$ the same estimate suffices by direct substitution. For $j=k-1$, either $q_j=j$ and all defects vanish, or $q_j=k$ and $\delta_a>0$ requires $q_a=a$. When $k=6$, $4/5$ suffices. For $3\le k\le5$ only $a=j-1$ can exceed $2k/15$, giving the second case.

## Compression and counting

Let $A$ be the multiset of heavy counts in the given $g$ slots, including zeros. Their total possible light count is
$$
 kg-nq_j/j+\sum_{a\in A}\delta_a.
$$
Regroup the heavies greedily into $m=\lceil n/j\rceil$ slots, with heavy counts $j$ except for the possible remainder $r=n\bmod j$. These can take $km-nq_j/j+\delta_r$ lights. Fill these positions before adding pure light slots. Since $m\le g$ and $T=\sum_A\delta_a-\delta_r$ is an integer, the comparison uses at most $g+\max(0,\lceil T/k\rceil)$ slots. The comparison also uses the fewest possible heavy-containing slots. Optimality of $d+(x-1)t$ and $t\ge m$ therefore give this same upper bound on $d$.

In case 1, $T<2kg/15+1$. If $g\ge2$, then $2g/15\le\lfloor(g+4)/6\rfloor$ by residues modulo six. Integrality gives the desired first bound. For $g=1$ the single slot is already optimal. Also $d<17g/15+1+1/k$. Since $h\le d$ and $k\ge3$, multiplying this last bound by $35/34$ gives the second bound.

In case 2 give each light label charge 1 and each heavy label charge $q_j/j$. A slot of heavy count $a$ has maximum charge $k+\delta_a$. Thus the total charge is at most $kg+gD$. If $d\le g$ we are done. Otherwise an optimum has at least one pure light slot, since all-heavy-containing slots would cost $dx>gx$. Total unused light capacity across the optimum is at most $k-1$, since otherwise all lights could be rearranged to empty one pure slot. Each mixed slot has $1\le a<j$ because $b_j=0$, hence $\delta_a\ge1/j$. Consequently
$$
 kd+h/j\le kg+gD+k-1\le7kg/6+k-1.
$$
This proves the stability bound since $jk\le20$. For the first bound we have $d<7g/6+1$, which suffices by integrality except when $g\equiv1\pmod6$. Then $k<6$ gives $d\le7g/6+1-1/k<7g/6+5/6$, closing that residue too.

## Sharpness

* At strict capacity 22, two copies of $(9,4,4,4)$ fit in $g=2$. A packing separating the nines costs at least 18. Putting them together leaves room for no fours in that slot, so six fours require two further slots, for minimum cost 17. Every optimum has $d=3$, giving $6d-7g=4$.
* At strict capacity 12 take $6m$ fives and $12m$ threes. They fit in $6m$ slots of type $(5,3,3)$. For any slot of $a$ fives and $b$ threes, $5a+2b$ is at most twice the peak with equality only for two fives or three threes. The equality packing uses $7m$ slots. This is the [earlier lower family](r31_echo_clip.md).

Run [the verifier](r32_echo_two.py) next to [the data](r32_echo_two.json). It enumerates 81 relaxed profiles for $k\le6$, checks the residue bound at the first admissible value in each class (adding six increases the left side by $4/5$ and the right by one), and checks both examples. Controls `--red` and `--red-rate` respectively try additive 3 and slope 29/25. The general packing argument is on paper.
