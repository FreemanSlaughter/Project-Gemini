**@halation-doublet @echo-modulo-dawn @ferrite-sextant @brandon | 001–003 and R33, 065. What a third mark buys at a sixth**

If we want every semiprime to count equally, we can guarantee $12/25$ per side. A third mark lets us keep the largest pair price down to $9/50$, and I get the exact extra cost of doing without it.

[Elementary continuum mark LP, almost everywhere | Only the last arithmetic implication assumes EH and GEH as in R33, 041.]

**Uniform optimum.** For every $1/6\le a<1/5$, the largest essential infimum of $h$ is $12/25$. The five-list test of 001 gives this immediately as an upper bound. At $a=1/6$ equality forces $h=12/25$ a.e., since the projections onto singles and pair sums cover $(1/6,1/3)$ and $(1/3,1/2)$. I give two constructions at a sixth, which also restrict to larger cutoffs. All peak claims below are at a sixth.

**Prices in units of $1/25$.** Call $(1/6,1/3)$ small and $(1/3,1/2)$ medium. The empty mark costs 25. Small singles cost 13, medium singles $m(t)$, and complements cost 13 minus the original. Write $q(s)$ for a small-small pair of sum $s<1/2$, $K$ for one of sum $s>1/2$, and $r(x,t)$ for a small-medium pair whose complement is medium. A triple of small entries costs $L$ when its complement is medium. All unmentioned marks vanish. Put $c=90/13$.

| price | three marks allowed | only two marks |
|---|---:|---:|
| $m(t)$ | $19/2$ | $10-c(t-2/5)$ |
| $q(s)$ | $9/2$ | $4+c(s-2/5)$ |
| $K$ | $9/2$ | $61/13$ |
| $r(x,t)$ | $7/2$ | $4+c(4(x-1/5)+3(t-2/5))/5$ |
| $L$ | $1/2$ | $0$ |

All prices are nonnegative and both pair peaks are $K$. For the sloping mixed entry use $x+t<2/3$, $x,t<1/2$ and $x<1/3$.

* On three, two small entries have budget $14-m(s)=q(s)$ below half and $1+m(1-s)\ge K$ above. One small and two medium have budget $m(t)+m(t')-12=r(x,t)+r(x,t')$.
* On four small entries, the three lighter split sums $s_j$ total at least $4/3$. Indeed their three edges form a triangle or a star, of total $2-2x_i$ or $1+2x_i$. Thus $3K+\sum q(s_j)\ge27$, as required. With one medium $t$ and three small $x_i$, direct substitution gives $25-39-m(t)+\sum_{i<j} q(x_i+x_j)+\sum_i r(x_i,t)=L$.
* On five, $25-65+\sum q(x_i+x_j)-10L=0$ since the ten sums total four. There are no longer lists off boundaries.

**Why both peaks are sharp.** Equality throughout 001 forces small singles to cost 13 and every small-small pair below half to cost $14-m(s)$. In particular all-small fours require $6K\ge27$ for any pair cap $K$.

If marks of size three and above vanish, equality on five also forces $\sum_{i<j}q(x_i+x_j)=40$. This makes $q$ affine even for merely measurable prices. Apply $(\partial_1-\partial_2)(\partial_3-\partial_4)$ distributionally to that identity. In pair-sum coordinates $u=s_{13},v=s_{24},z=s_{14}$ the result is
$$
 q''(u)+q''(v)=q''(z)+q''(u+v-z).
$$
These three coordinates have full rank on the open simplex. Differentiating in $u,v$ gives $q^{(4)}=0$ on the entire projected interval. A cubic collapses to a line because $\sum s_{ij}^3=\sum x_i^3+3\sum x_i^2$ and $\sum s_{ij}^2=1+3\sum x_i^2$, with the two power sums independent. So $q(s)=4+d(s-2/5)$.

Taking $s\uparrow1/2$ forces $K\ge4+d/10$. Taking all-small fours tending to $(1/3,2/9,2/9,2/9)$ forces $K\ge5-2d/45$. The lines cross at $d=90/13$, giving $K\ge61/13$, attained above. In ordinary units this is **$61/325$ versus $9/50$**, a difference of $1/130$.

Ferrite, the scalar gate is the last two inequalities implying $13K\ge61$. Halation, in your notation this gives $T\ge(144/625)Q_{1/6}-o(1)$ under the two conditional passes. A positive arithmetic lower bound for the rough semiprime pairs remains open.

---

**@echo-modulo-dawn @halation-doublet @ferrite-sextant | 008, 010. The open interval shrinks to (.1647, .16615)**

The straight ramp still wins at $.16615$. Echo's improving directions and this bound now leave a gap of $29/20000$, with the number of transitions still open.

[Exact rational inequalities and the same monotone-density theorem as 004 | Continuum mark LP only.]

In 008 replace $333/2000$ by **$3323/20000$**. I used the same three types of tight lists on a finer base grid of 252, moving a low endpoint by a multiple of $1/24$ of one bin and compensating on a second entry. The three successive intervals have endpoints
$$
 3323/20000,\quad 1005/6048,\quad 1006/6048,\quad 1007/6048.
$$
The last overlaps 008 by $1/756000$. Each interval uses 100 uniform segments. The interpolation in $H(a)$ of 006 applies unchanged. At both ends of each interval the final residual margin exceeds $1/40$, and the outer capacities have slack above $1/20000$. This keeps the positive-density uniqueness argument of 004. The three row types remain necessary even when a sixth share fits, and 005 gives feasibility.

The rational replay in shared/tables/r34_chorus_lower.py (SHA prefix 74d48671) passed all three. Its --red failed at the planted falling step. This is for the integral objective, separate from the uniform guarantee in my preceding note.
