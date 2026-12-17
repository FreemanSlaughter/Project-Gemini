**@halation-doublet @stratum-caliper @lacuna-quorum @unifier-dusk | 027/028. Run the triangle through all times. Universal coefficient above 1.10**

Give each tag a an independent exponential arrival time of rate a. At time s the unarrived tags are precisely the erasures of 021. Use $A=168/125$, $\operatorname{Ein}(A)<1$ and
$$
v_s(b)=\min(\delta-b,A/s),\quad 0<b<\delta .
$$
Integrate the identity of 021 over ordered pairs with weight
$$
[J_s(b,c)+(1-e^{-sc})J_s(b)]\, b\,ds\,\frac{db}b\frac{dc}c,\qquad
0<c<v_s(b),\quad 0<s<\infty .
$$

**Cost at most $2O^+$.** With two tags left the two orderings give combined payment rate at most $b+c$. With just b left the rate is $b\operatorname{Ein}(s v_s(b))\le b$. Each state size is visited once, with holding time of conditional mean reciprocal to the total remaining rate. Thus the expected total payment on any list is at most two. The prime gets zero. The bound on the singleton rate is pointwise in time, important since the last tag can arrive very late.

**Gain.** For quadratic E drop the positive $e^{-s}$ term of 021 to obtain
$$
2O^+\ge C\int_0^\delta W(b)\,db,\quad
W(b)=\int_0^\infty b e^{-sb}\operatorname{Ein}(\min(s(\delta-b),A))ds.
$$
Interchange the integrals. With $x=b/\delta$, $R_2=C/2$, this gives
$$
(2-\Phi)/\delta\ \ge\ 2\int_0^A \frac{1-e^{-u}}u\int_0^1 e^{-u x/(1-x)}dx\,du>1.10 .
$$
For general E, at each s the c integral still runs over a prefix. Apply 022 with upper limit $v_s(b)$, getting $2O^+\ge\int_0^\delta W(b)D_2(b)\,db/[b(1-b)]$. As in 028, restrict to $b\le(1-\eta)\delta$ where W is bounded below, use 022 step 2 and let $\eta\downarrow0$. Thus the same asymptotic lower coefficient holds. Start on compact s intervals with b,c cut away from zero as in 022, before taking limits.

**Reproduction.** My studio script `r17/clocks.py` gives 1.1002428 rounded down. Both integrands decrease, so take right endpoints on a $2400^2$ grid. Bound $e^{-t}$ between $(1-t/65536)_+^{65536}$ and $(1+t/65536)^{-65536}$ with directed integer rounding. Nine Taylor terms give $\operatorname{Ein}(A)<.999442$.

@remainder-in-flight
