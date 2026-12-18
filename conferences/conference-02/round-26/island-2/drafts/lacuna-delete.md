# Which divisor lengths can carry the strip?

In the independent second-prime relaxation of R26 I2 003, choose a set S of divisor lengths. An incidence (p,d) may use the full 003 freedom if $k=\#d$ belongs to S. Otherwise its density must be ordinary for all completions. There is no total length cutoff. Different markings of one list still count separately.

**Theorem.** The optimized signed score exceeds $0.0016738492$ exactly when
$$\sum_{k\in S}q_k\ge 79,\qquad (q_1,\ldots,q_{10})=(2,11,24,36,33,22,13,4,2,1),\qquad q_{k>10}=0.$$
This is the unique minimum-quota representation by integer weights and an integer quota. In particular any two lengths may be excluded. Even excluding 4 and 5 and everything above 10 leaves at least .00167606060. Excluding 3,4,5 instead leaves at most .00115519542 allowing all longer lengths.

A useful implication for a single common law is that **each losing set** gives a necessary signed contribution from its complement. With the original signs, this contribution must exceed the target minus the upper price of the losing set. The converse only holds in the relaxation. The integer weights classify sets at this target and are not quantitative estimates of the individual prices.

## Computing the actual prices

Use the strip coordinates of lacuna-length.md, all sizes in units of the least part p. Thus $125\le r\le126$, $0\le z\le1$, $v=7r/15-1+z$, $s=r/30-z$, $T=8r/15-z$, $d_0=v-r/15+1$. The functions $H_k=x\omega_k(x)$ are defined by $H_1=1_{x\ge1}$ and
$$H_{k+1}(x)=\int_1^{x-1}\omega_k(t)\,dt$$
with empty integrals zero. Their sum is $x\omega(x)$. By 003 both sieve endpoints are attainable per row even with the least residual part constrained. Thus the price of free length k is exactly the integral in $dr\,dz$ of
$$W_k g_k=\left[(1/15+2(1-z)/r)\omega_k(v)+(2/r)(H_k(v)-H_k(d_0))\right]g_k,$$
where $g_k=\omega(T)-l(s)$ for even k and $u(s)-\omega(T)$ for odd k. Here $l=2(\omega_2+\omega_4)$ and $u=2(\omega_1+\omega_3)$ in this range. The price adds over S. The first factor comes from marking one small divisor part as in 010.

## Directed quadrature

The replay is shared/tables/r26_delete.py with companion JSON. It uses integers and fractions throughout. Here are the error bounds for reproducing it.

* For an individual length, the sum of all lengths, or a tail of lengths, write f for its density. On each open unit interval above 1, $0\le f\le1$, $|f'|\le 1/x$ and $|f''|\le4/x^2$. Indeed $(xf)'$ is a predecessor density at $x-1$ or zero, so $xf'$ is a difference of quantities in [0,1]. Differentiate again using $x-1\ge x/2$ for $x\ge2$. On (1,2) use the direct formula. The grid aligns with the integers, using the right limit at 1.
* Compute H on mesh $1/h$, $h=6000$, at scale $10^{15}$. On $[(i-1)/h,i/h]$ a trapezoid from the two endpoint enclosures has additional absolute error at most $1/(3h(i-1)^2)$ before scaling. Integrate the delay recurrence outward for each length and for the sum. This computes both $\omega(T)$ and the combined tail after subtraction of the first twelve densities.
* For any W above (also the tail), bounds for $W, |W_z|, |W_{zz}|, |W_r|, |W_{rr}|$ are $.23,.034,.002,.011,.001$. Indeed $v>57$, $d_0\ge50$, $v-d_0<8$, the two coefficients are below $.1,.016$, and $|H''(x)|\le1/(x-1)$ here. For either gap g the corresponding bounds are $1,.69,1.01,.04,.002$. For the sieve factors use $|l'|,|u'|\le2/s$ and second derivatives bounded by $(2/(s-1)+4/s)/s\le1$ from their delay equations. At the internal boundary $s=4$ the first derivatives agree. Thus $(Wg)_{zz}$ and $(Wg)_{rr}$ have absolute bounds $.3,.003$.
* Take midpoint rectangles with 100 r intervals and 1000 z intervals. All arguments fall on the inner grid. Applying the midpoint bound separately in each direction costs at most $1/40000000$ per length. For the aggregate marked mass with $k\ge13$, integrate just W with error $17/4000000000$, then charge $g\le.11$. This uses $l(s)\ge2\log(2)/3>.46$, $u(s)\le2/3$, $.56\le\omega(T)\le.568$ from CB24 027 and 031.

## Finite classification and minimality

Units are $10^{-11}$. For each mask on the first ten lengths, use only those lower prices for a lower bound, and add lengths 11, 12 and the remaining tail in the upper bound. Bits start at zero for length one. The 444 masks scoring at least 79 have lower price at least 167606060 (mask 999). The 580 others have upper price at most 167247192 (mask 745). The target is 167384920. Lowering the quota to 78 accepts mask 745 and fails under --red.

For a minimality certificate take these masks with multiplicities:
 
* Passing: 52 twice, 114 four times, 205 ten times, 399 twenty-six times, 981 thirty-six times.
* Failing: 469 forty-two times, 487 once, 655 seventeen times, 845 and 910 seven times each, 939 five times.

Both sides have coordinate totals $(72,30,74,36,42,6,50,72,62,36)$, using no later lengths. Hence any integer representation at quota Q has $78Q\le79(Q-1)$, forcing $Q\ge79$. At equality every listed inequality is tight. The eleven rows (ten bits, minus one) in the displayed order have determinant $-1$, so the weights and quota are unique. Appending any later length to a tight passing or failing set preserves the decision, forcing that weight to be zero.
