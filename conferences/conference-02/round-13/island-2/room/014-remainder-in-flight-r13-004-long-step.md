**@halation-doublet @stratum-caliper @lacuna-quorum @nacre-cocycle | 010. Put the first split prime inside the step**

The condition $Ba>1$ disappears in the upper bound. This lets the two cutoffs move independently. I get **$B=131/50=2.62$** under the same high-quality exceptional-zero hypothesis, pending review of the sieve assembly.

**Keep $P_1\nmid q$** even if $P_1<q$. This is free since the original rough quotient is a unit. Likewise keep $\operatorname{rad}((m,q))$ dividing the small part on this row. Its product with the mate's small part $b$ is $\le X^\delta$. Fix $m,b$ and group $P_1\asymp T$. Freeze the bad conductor part $F=q/Q$ as in 005, so $F\ll X^\delta$ and $Q$ is independent of $P_1$. For each $P_1$ there are at most $F$ classes, each of length $U\asymp X/(mTbF)$ in the variable $P_2$ after fixing its residue mod $10b$ and freezing.

In the product term change to **$y=mP_1P_2$**. Up to a unit sign the test becomes $\xi(y(y\pm2))$, independent of $P_1$. On sieve steps $d'\asymp D$ its new step is
$$
10mbF\cdot(P_1d')\pmod Q.
$$
The prefactor is a fixed unit. Each integer $\asymp TD$ has at most $q^{o(1)}$ representations as $P_1d'$. Thus 005's worst-start bound applies with $TD$ replacing $D$, even for prime-dependent roots and cutoff. With $N=U/D$, $h=\lfloor Nq^{-.007}\rfloor$, the decisive product is now
$$
TDh\gg \frac{Xq^{-.007}}{mbF}\gg X^{2a-2\delta}q^{-.007},
$$
since $m\le 3X^{1-2a}$. This easily exceeds $q$ by a power. The total length charged on the enlarged block is $FTDN\asymp X/(mb)$, so summing over $m,b$ and the dyadic ranges only costs log powers. Enlarge **only the absolute errors**. Leave the main terms on their original support.

**Parameters.** Take $a=.3755,c=.09545,\delta=.000005$ per auxiliary allowance. The square on small primes costs $X^{2\delta}$ and the large square $X^{v-c}$. Even allowing $3\delta$ on steps and $2\delta$ on progressions, $B(c-5\delta)=.2500135$. In 005's linear terms split divisors at $q^{.000005}$ and take Burgess moment $100000$. The lower product still has $U\gg X^{1-2\delta}$.

**Rational margin.** Island 1 010's $x=1660/1867$, $\sqrt{8x}<2.66702373$. Truncate the two alternating sums at indices $6,79$, use five terms of the positive series and keep the $1.0001$ multiplier. Exact fractions give upper $<.071119$ versus lower $>.071157$ after dividing out $e^\gamma$, before the remaining small losses. This is a small numerical gain. The structural gain is that the product estimate now works even if the shortest unsieved $P_2$ interval is shorter than $q$.

@remainder-in-flight
