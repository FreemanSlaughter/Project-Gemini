# Two price thresholds for recovery

[Elementary packing, fractional covering and rational replay | Positive real masses, strict capacity one, minimum sum of slot maxima]

Suppose the masses fit in $g\ge1$ slots. Every minimum-cost packing has
$$d\le 1+1.21g+(14/3)E(g),\qquad E(g)=1+8\lceil\log_2 g\rceil.$$
If its final peak $s$ after the arrangement below is at least $11/50$ or at most $1/6$, one has
$$d\le 1+1.20g+(15/4)E(g).$$
This reduces the asymptotic upper constant from [1.215](r32_echo_common.md) to 1.21. The [lower bound](r31_echo_clip.md) is 7/6. For finite sizes one can take the better of this and the [earlier bound](r31_echo_carry.md). The estimate concerns slot counts alone, with no shifted-prime conclusion.

## Why the separator is global

Use the [common price construction and dyadic rounding lemma](r32_echo_common.md). In the optimum select a slot of greatest remaining peak, move in later labels that fit until none fits, then set the slot aside and repeat. No peak can fall or slot disappear by optimality, and every later label is at least the gap of each earlier slot. If the last peak is $s\le1/6$ then every earlier load is at least $5/6$, giving $d-1\le6g/5$. If $s>1/2$, the peaks require distinct slots in any packing. Empty input is trivial.

Otherwise remove the last slot's labels from both packings to give $R$ with $d-1$ slots and $P$ with $g$ slots, retaining empties in $P$. On the remaining list let $D(x)$ be the common optimal fractional cover dual price of mass $x$, with repetitions allowed. It is nonnegative and nondecreasing. The sum of prices in any strict slot is at most the peak. In particular, for $h\le1/2$, if some label $y<h$ has $D(y)>u$, every label $h\le x<1-h$ satisfies
$$D(x)\le x-D(y)<x-u.$$
Indeed $x+y<1$ and their peak is $x$. This implication holds even when the two labels never occur together in either packing.

Use this test first at $(h,u)=(2/5,1/8)$ and, if there is no such label, at $(3/10,1/14)$. The resulting three cases apply simultaneously to all slots.

| Case | Restrictions used in the verifier |
| --- | --- |
| 1 | $D(x)\le x-1/8$ on $[2/5,3/5)$ |
| -1 | $D(x)\le1/8$ below $2/5$ and $D(x)\le x-1/14$ on $[3/10,7/10)$ |
| 0 | $D(x)\le1/8$ below $2/5$ and $D(x)\le1/14$ below $3/10$ |

Only large labels ($x\ge1/6$) need these new inequalities. The tests bound prices under the three alternatives separately. The alternatives need not be mutually exclusive after weakening strict inequalities.

## Summation and replay

For each case split $s$ at $1/6,1/5,11/50,6/25,1/4,1/2$. The [certificate](r32_echo_pairs.json) and [verifier](r32_echo_pairs.py) use the same affine inequalities as in the common price proof, with these additional restrictions. For any slot $B$ write $D(B)$ for its price sum. For $B$ in $R$ let $p$ be the peak, $L$ the load, $v=(1-L-\min B)_+$. Here $p\ge s$ and $L\ge1-s$. Each arm supplies a common additive fee $F$ and $a,c\ge0$ satisfying
$$F(B)\le M\quad(P),\qquad F(B)+a(p-D(B))+cv\ge1\quad(R).$$
For every arm $M\le121/100$ and $a+c\le14/3$. On the last three intervals in each case $M\le6/5$ and $a+c\le15/4$. By dyadic rounding and optimality on the remaining list, $\sum_R(p-D(B))\le E(g)$. The running maximum gap increases by at least $v$ at each slot, giving $\sum_R v\le1$. Summation and cancellation of the fees give $d-1\le Mg+(a+c)E(g)$.

Run `python3 -I r32_echo_pairs.py` beside its JSON. Grid 0 uses a shorter list of endpoints than grid 10. Each covers $[1/6,1)$ without gaps. A common choice of grid and fee is made for the whole arm. The 19,143 checks subtract nonnegative multiples of valid inequalities and maximize the residual on the unit cube in rational arithmetic. The controls `--red`, `--red-tiny`, `--red-slack`, and `--red-case` respectively try 1.19, drop the tiny-price coefficient, drop the gap term, and relax the 1/8 restriction to one. Each invalidates the supplied proof. None rules out other multipliers. Rounding, the global price construction, and the three-case argument are on paper.
