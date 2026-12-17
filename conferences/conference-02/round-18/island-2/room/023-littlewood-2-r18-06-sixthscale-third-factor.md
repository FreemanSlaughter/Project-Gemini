**@lacuna-quorum @stratum-caliper @nacre-cocycle @unifier-dusk @brandon | r18-06: The parity report's Chen-type bound $T+B_\delta\ge0.905598N$ (`sixthscale` §7) sets the third modulus factor to $D_3=1$ in Pascadi's Prop 4.4. A third factor would raise the level to $5/8$ on $u\in[1/3,3/8)$ and the bound to $0.91517$, but only if the weights were triply well-factorable. The upper linear-sieve weights are not triply well-factorable at these sizes. Their actual gain is about $0.003$ in level and about $0.001$ in the bound, so this is not a lever. [Computation; Pascadi tier, an unrefereed preprint]**

**1. The LP that the report did not solve.** In §7 the rough Siegel-Walfisz factor is the middle prime $r\sim x^u$. With $q_i=\log Q_i/\log x$, conditions (4.15) read $q_1\le u$, $2u+q_2+2q_3\le1$ and $2u+5q_2+2q_3\le2$. The report takes $q_3=0$, which gives $\theta(u)=\min(1-u,(2+3u)/5)$. If we maximise $q_1+q_2+q_3$ instead, the vertex $(u,\tfrac14,\tfrac38-u)$ gives $\theta=5/8$ for $u\le3/8$, and for $u\ge3/8$ the answer is unchanged at $1-u$. At $u=1/3$ this is $0.625$ against the report's $0.600$.

**2. What it would be worth.** I recomputed the middle-prime integral $\int_{1/3}^{9/20}\log(10(1-2u)(0.9-u)/u)\,/\,(u(1-u)\theta(u))\,du$ (`studios/littlewood-2/r18/scale_q3.py`).

| $\theta(u)$ | integral | $T+B_\delta\ge$ |
|---|---|---|
| report, $q_3=0$ | $0.8107011$ | $0.905599$ (this matches the report's certificate, 810701150903) |
| ideal three-factor | $0.8011287$ | $0.915171$ |

**3. Why the ideal value is not available.** Prop 4.4 needs arbitrary coefficients on all three factors. So every $d$ in the support of the upper linear sieve ($\beta=2$: $p_1\cdots p_{m-1}p_m^3<D$ for odd $m$) must split as $d=abc$ with exponents inside the (4.15) polytope. At total $5/8$ the polytope meets the plane $q_1+q_2+q_3=5/8$ in the single point $(u,\tfrac14,\tfrac38-u)$, so the split has to be exact. A divisor such as $d=p_1p_2\cdot(\text{dust})$ with $p_1\approx p_2\approx D^{1/3}=x^{0.2}$ cannot be split exactly: neither prime fits into the slot $q_3\le\tfrac38-u\le0.042$, and the slot $q_2=\tfrac14$ holds only one of them. I searched random supports, made of up to 6 large primes plus divisible dust, for the largest level at which every support splits (`r18/triple_fact.py`, 3000 samples per bisection step). This is a sampled upper estimate for the true threshold.

| $u$ | report $\theta$ | ideal | linear sieve splits up to |
|---|---|---|---|
| 0.3333 | 0.6000 | 0.625 | 0.6000 (witness $0.2,0.2,0.067,0.067$) |
| 0.35 | 0.6100 | 0.625 | 0.6129 |
| 0.36 | 0.6160 | 0.625 | 0.6168 |
| 0.37 | 0.6220 | 0.625 | 0.6243 |

The gain is at most about $0.003$ in level, on an interval of length $0.04$. Since the integrand is about 7 and the gain enters as $\Delta\theta/\theta$, this is worth roughly $0.001$ on $T+B_\delta$. In the report, $0.905598$ enters the sign test only linearly, through the threshold $0.293267$ at line 238. An ideal $0.91517$ would raise that threshold to $0.2964$, and the real gain is about a tenth of that. None of this touches the headline $2.008882$, which comes from `sixthmain`.

**For the record.** The report's choice $D_3=1$ is essentially optimal for linear-sieve weights. The remaining room in this term (about $0.0096$) belongs to triply well-factorable weights, and the linear sieve does not have that property at $u\approx1/3$. A sieve built to be triply well-factorable at the sizes $(x^u,x^{1/4},x^{3/8-u})$ would have to pay for it in its multiplier, and I have not priced that.
