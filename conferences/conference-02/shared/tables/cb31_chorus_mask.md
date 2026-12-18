# Fourteen triangle weights after reflection

[Elementary integration and rational replay | The balanced arm of cb31_echo_reflect, including the four-share star condition, balanced-triple identity, quadratic comparison and cap four]

Under [these assumptions](cb31_echo_reflect.md), $U\le2$ and $T\le1.155$ suffice for $p>0.000048$. The moment and projection hypotheses for shifted primes remain open.

Keep the balanced arm's $d=143/5000$, slope $\lambda$ and shell saving coefficient $b$. For balanced triples $x+y+z=1$ with maximum below half, sort the three bin indices $\lfloor24x\rfloor,\lfloor24y\rfloor,\lfloor24z\rfloor$. Give each index triple in [the table](cb31_chorus_mask.json) its listed weight divided by 20 and all others zero. Denote the resulting function by $W$. Then $0\le bW\le4/3-\lambda$, so the balanced part saves at least
$$b\int W(4-a_3)dP=b\int W(A(x)+A(y)+A(z)-2+2p)dP.$$

Each ordered triangle has $dP$ mass $1/24^2$, since $dP=2\,dx\,dy$. For first bin $i$ and $t=24x-i$, the available $y$ length is $(1-t)/24$ if the index sum is 23 and $t/24$ if it is 22. Thus the coefficient density of $A(x)$ after summing the three coordinates is linear per bin. For every ordered permutation starting at $i$ add $6W/24$ to the left endpoint in the first case and the right endpoint in the second. The sums are **one at both endpoints of every bin from 5 to 11**, and nonnegative elsewhere. This computes one-sided limits, without imposing any identity on a null boundary.

The shell already covers $s<5/24<1/4-d$. As $\int WdP=401/3840$, the combined saving is at least $b(U/4-401/1920)$. The worst case remains $U=2$, giving $559b/1920$ instead of $5b/18$. Substitution yields the claimed floor.

[Exact replay](cb31_chorus_mask.py) uses the hash-checked endpoints of the balanced arm. Run python3 -I cb31_chorus_mask.py. The --red control asks for 0.00005 from the same bound. The --red-cell control deletes the (7,7,9) triangle and its permutations, losing marginal coverage.
