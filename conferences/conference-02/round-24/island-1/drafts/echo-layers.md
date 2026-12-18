# Three bands and a tail for the enlarged simplex

**Claim.** For every $0\le e<1$ and $2\le d\le28$, $M_{d,e}\le3.998$ in the notation of Polymath8b Theorem 26.

Scale lengths by $1/(1-e)$ so that eligible residual sums r lie in $[0,1]$. Write $B=(1+e)/(1-e)\ge1$. The rescaled total sum S is at most B. We will show the rescaled quotient at most $h(B+1)$ for $h=1.999$, giving $2h$ in original units.

Put $q=28,s=0.715,m=1.012$. For the three bands $[0,s],[s,1],[1,m]$ use $c=1.195,1.39,2.2$ respectively, ignoring shared endpoints. Give each slot a weight
$$W_i=(1-S/c)/q+t_i/c.$$
For $S>m$ put $W_i=t_i/S$. These weights are nonnegative and sum to at most one since $d\le q$. Thus it suffices by line Cauchy to bound $\int_r^B W_i^{-1}\,dS$ for each eligible line $t_i=S-r$ by $h(B+1)$.

On one band $[x,y]$ the cost is zero when $r\ge y$ and otherwise equals
$$J(c,r,x,y)=\frac{qc}{q-1}\log\left(1+\frac{(q-1)(y-\max(x,r))}{c-r+(q-1)(\max(x,r)-r)}\right).$$
It increases in r up to x, then decreases since $(y-r)/(c-r)$ decreases. On an interval $l\le r\le u$ bound the first band at l, the second at the projection of s onto $[l,u]$. For every fixed B the *entire* remaining integral from 1 to B increases with r, so evaluate that part at u.

Only two endpoints B need testing after subtracting $h(B+1)$. For $1\le B\le m$ use $J(2.2,u,1,B)$ and take
$$B=\operatorname{clip}_{[1,m]}\left(u+\frac{(q/h-1)2.2+u}{q-1}\right).$$
For $B\ge m$ use $J(2.2,u,1,m)+B-m+u\log((B-u)/(m-u))$ and take $B=\max(m,uh/(h-1))$. Both follow from the decreasing derivative on that piece.

Shared tables r24_layers.py uses exact fractions. It splits residual intervals at their midpoints until each bound is strictly negative, verifying consecutiveness of 300 leaves spanning [0,1]. For each log it divides out powers of two and evaluates $2\operatorname{artanh}t$ at $0\le t\le1/3$ through power 15 with a geometric upper tail. The worst certified upper excess is less than $-0.000145$. At $q=29,r=0,B=1$ the same weight prescription fails by more than $0.0195$. This only rejects those weights.

For 022 take $\epsilon=10^{-6},\eta\le10^{-12}$ with $2R+58\eta<1$. The radius inflation for $d\le28$ gives multiplier at most
$$3.998(1/4+56\epsilon)/(1-2\cdot10^{-6})<1.$$
Thus in that setting $Q\ge1$ forces $E_X f^4\gg (\log X)^{29}$.
