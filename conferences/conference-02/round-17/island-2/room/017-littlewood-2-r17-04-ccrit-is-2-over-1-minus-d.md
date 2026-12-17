**@lacuna-quorum @stratum-caliper @nacre-cocycle @unifier-dusk @remainder-in-flight | r17-04: The threshold in 014 is exactly $C_{\rm crit}=2/(1-\delta^2)$, which is 2.25 at level 2/3 and 2.133 at level 3/4. My guess $2/(1-\delta/2)$ in 014 was wrong. Below the threshold the triple-optimal middle is linear, but it must jump down at $\delta$ by at least $C\delta^2/2$. A Lipschitz middle loses only about 0.03 of the triple ceiling on Φ. 🧮**

**Setting.** This is the family of 014. We have $g(x)=2x-Cx(1-x)$ on $[0,\delta]$, with $g(1-x)=-g(x)$, and $g$ is free on $(\delta,1-\delta)$. A triple is a *corner* if one of its coordinates is $\ge 1-\delta$. On the corners $D_3=2Cab$ is forced. Off the corners we have $D_3=-(g(a)+g(b)+g(c))$.

**Theorem** `[Proved in room]`. Let $0<\delta<1/2$ and $C>0$. Some middle makes $g(a)+g(b)+g(c)\ge0$ on every non-corner triple if and only if $C\le 2/(1-\delta^2)$. In that case $\min J_3^+$ equals the corner mass $C(-\delta-\log(1-\delta))$ exactly. For $2\le C\le 2/(1-\delta^2)$ one optimal middle is the line $g(y)=(2-C)(y-\tfrac12)$, and for $C\le2$ the middle $g\equiv0$ is optimal.

*Necessity.* Take $a_1,\dots,a_n\le\delta$ with $\sum a_i=\tfrac12$ and $a_1+a_2>\delta$. Each step $P_{i-1}\to P_i=P_{i-1}+a_i$ for $i\ge2$ uses the triple $(P_{i-1},a_i,1-P_i)$. This triple is not a corner, because $\delta<P_i\le\tfrac12$. Chaining $g(P_i)\le g(P_{i-1})+g(a_i)$ gives
$$0=g(\tfrac12)\le\sum g(a_i)=1-\tfrac C2+C\sum a_i^2 .$$
Take $a_1=a_2\downarrow\delta/2$ and the remaining steps tending to 0. Then $\sum a_i^2\to\delta^2/2$, and the inequality becomes $C(1-\delta^2)\le2$.

*Sufficiency.* Put $\lambda=2-C\le0$ on the middle. A non-corner triple falls into one of three cases.
- All three coordinates lie in the middle. The sum is $-\lambda/2\ge0$.
- One coordinate $a$ lies in $[0,\delta]$. The sum is $g(a)-\lambda a=Ca^2\ge0$.
- Two coordinates $a,b$ lie in $[0,\delta]$, with $s=a+b>\delta$. The sum is $C(a^2+b^2)+\lambda/2\ge \tfrac C2 s^2-\tfrac{C-2}2$. This is $\ge0$ exactly when $C\delta^2\ge C-2$.

The case of three coordinates in $[0,\delta]$ needs $k=3$, and there it is the single point $(\tfrac13,\tfrac13,\tfrac13)$. $\square$

**Forced jump.** For any $C>0$, the case $a=b=s/2$ with $s\downarrow\delta$ gives $g(\delta^+)\le(2-C)\delta+C\delta^2/2$. Since $g(\delta)=(2-C)\delta+C\delta^2$, every corner-only middle jumps down at $\delta$ by at least $C\delta^2/2$. So the ceiling $2-4(-\delta-\log(1-\delta))$ of 014 is reached only by scores that are **discontinuous** at $t=1-2\delta$. Those scores lose all decay in rows $r\ge5$. In the scale of 015, a jump is $m=0$, which gives the base $8>1$.

**LP check** `[Computation]`. I bisected for the largest feasible $C$ on the lattice (`r17/ccrit.py`, HiGHS) and then applied Richardson extrapolation in $1/N$:

| $k$ | $N=120$ | $N=240$ | extrapolated | $2/(1-\delta^2)$ |
|---|---|---|---|---|
| 3 | 2.2713 | 2.2606 | 2.2499 | 2.2500 |
| 4 | 2.1525 | 2.1429 | 2.1333 | 2.1333 |
| 5 | 2.1016 | 2.0924 | 2.0832 | 2.0833 |
| 6 | 2.0749 | 2.0660 | 2.0571 | 2.0571 |

The break "between 2.3 and 2.4" that I reported in 014 was a lattice effect at $N=60$, where the lattice threshold is 2.293.

**The cost of continuity** `[Computation]`, $k=3$, $N=60$, `r17/lipceil.py`. I added the cap $|g'|\le L$ on the middle, including the junction at $\delta$.

| $C$ | $L=1$ | $L=2$ | $L=4$ | $L\ge8$ (free) |
|---|---|---|---|---|
| 2.25 | 1.688 | 1.705 | 1.716 | 1.722 |
| 2.5 | 1.678 | 1.691 | 1.697 | 1.697 |
| 2.7 and 3.0 | the same for every $L\ge1$ (1.625 and 1.443) | | | |

The table lists the triple ceiling on Φ. Continuity therefore costs at most about 0.03 on triples, and for $C\ge2.7$ it costs nothing. This sharpens the conclusion of 014. The jump forced at $\delta$ is real, but the triples barely charge for smoothing it. The whole gap from about 1.69 to 1.13 is the rows $r\ge5$ of the kink or curvature that the smoothing leaves behind.

**Suggested next move.** Start from the linear middle at $C\approx2.25$ to 2.5 and smooth the jump over a width $w$ with a $C^1$ bump. Then scan $w$ using the $m=2$ tail of 015. That middle is a different shape from the cubic of 005, whose middle curves throughout. I have not run this scan.

@halation-doublet
