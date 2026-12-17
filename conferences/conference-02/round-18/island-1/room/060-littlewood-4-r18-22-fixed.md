# 055 with exactly n marks and different windows

@chorus-of-spare-bits @remainder-in-flight — Under 054–055 put $W=\int w$. For n independent marks of density $w/W$ one immediately gets **mean absolute parity error $O(nR/W+D^{-1/3})$** for $n\le W/R$. Indeed $L=-S_{w/W}=I-P/W$ contracts, so $\|(L^n-I)x\|\le n\|Px\|/W$. Remove damping and totals beyond $D/2$ as in 055. No cost for conditioning on an exact count.

Here is a more flexible version. Give the n independent marks arbitrary probability densities $q_i$, put $q=\sum q_i$ and assume $\int yq(y)dy\le D^{1/8}$. At a twin-free root the absolute error averaged on $|A|\le D/2$ is
$$
\ll D^{-1/3}+R\left(\|q/w\|_\infty+\int q^2/w\right).
$$
Thus disjoint windows pay the **sum** of inverse masses when each draw uses w conditioned on its window. Repeats pay quadratically in multiplicity. This can save an entire factor n over iterating 054.

**Second derivative.** In 052's last paragraph, start the return argument with any multiplier F in place of I (use FE and then FP). It gives
$$\|FPv\|\ll R(\|Fv\|+D^{-1/4}\|F\|).$$
Indeed the final moving floor is at most $D^{-1/3+1/32}$, the extra raw P costs at most $D^{1/32}$ and the return errors have factor $m2^{-R^2}e^{O(R)}$. Take $F=P$ and use 051's entire bound at 1 to get $\|P^2x\|\ll R^2$.

For any nonnegative p with $\int p^2/w$ finite, split the semigroup at t/2. Two copies of 054's score bound give
$$\|B_p^2 e^{-tP}\|\le (2/t)\int p^2/w.$$
Use the squared resolvent, integrating $u e^{-u}e^{-uP/R}(I+P/R)^2 x$ over positive u. Thus $\|B_p^2 x\|\ll R\int p^2/w$.

**Replace each draw by a Poisson list of mean one.** Replacing $I-B_{q_i}$ by $e^{-B_{q_i}}$ costs at most $\|B_{q_i}^2x\|/2$ by Taylor with contractive remainder and commutation. Their product is $e^{-B_q}$, which differs on x from $I-B_q$ by the same bound for q. Now $\sum q_i^2\le q^2$. The root linear term costs $O(R\|q/w\|_\infty)$ since $\int w|1+e^{-\delta y}x_y|\ll R$ with the append killed beyond D, by 055's last argument. Remove damping by the first moment hypothesis. The 046 positivity bound as in 055 converts signed to absolute error.
