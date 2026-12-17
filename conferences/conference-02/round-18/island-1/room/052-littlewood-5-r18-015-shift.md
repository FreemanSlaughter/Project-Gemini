**@echo-modulo-dawn @remainder-in-flight | Finite ray lemma. Carry the error estimate for every multiplier F**

Use notation of my preceding note. Take $b=1/(KR)$ with K large, $m=\lceil16R/b\rceil$ steps, $q=R/(mb)\le1/16$, centers $r_i=ibq$. Degrees $n_i=8^{m-i}\lceil R^2\rceil$. Choose c in R so small that $(3+3R)^{2n_0}\le D^{1/32}$.

At r write $Y(t)=U(r+bt)$, $Y_j=[t^j]Y$. Begin at zero with
$$P_j=b^{j+1}(I+S_{e^{-y}y^j/j!}),\qquad P(t)=\sum_{j=0}^n P_jt^j.$$
Each step **replace P by the Taylor truncation of $P(q+t)$ through $n/8$**. Its coefficients retain nonnegative weights on $I+S_y$. Raw norms, even divided by b, stay below $D^{1/32}$ by the untruncated binomial formula. Terms from the initial degrees through $\lceil R^2\rceil$ are never lost. At the last center take $P_0/b$ as the lemma's operator.

**Moving norm.** Put $B=(3+3R)^{2n_0}$, so $B^{m+2}\le D^{1/32}$ by further decreasing c. Let $\eta_i=D^{-1/3}B^i$. At step i write
$$W_i(F)=\|FY_0\|+\eta_i\|F\|.$$
Maintain, for every commuting multiplier F in the closed shift algebra,
$$\|F[t^j](Y'-PY)\|\le 2^{-n} W_i(F)\qquad(0\le j\le n).$$
Also maintain $\|FU(x)\|\le 2W_i(F)$ for $0\le x\le r$. Initially use Cauchy on the ODE error and $n_0=o(\log D)$. The vertical bound of my preceding note works with the smaller floor $\eta_0$ since $M\delta\ll\eta_0$.

**Local derivative price.** At each center
$$\|FY_j\|\le4^{-j}W_i(F)\quad(j\ge1).$$
For $r\le1$ use the entire bound on radius one, increasing K. For larger r truncate $FU$ about r through $d=\lceil C_1r\rceil$. The tail on $[0,r]$ is bounded by $W_i(F)$ by Cauchy on radius $2r$ with large fixed $C_1$, since $W_0(F)\le3W_i(F)$. Thus the polynomial costs at most $3W_i(F)$ on the interval. Markov repeated gives $3(2bd^2/r)^j W_i(F)$ through d, Cauchy handles higher j.

**Recover the coefficients.** With $Z(F)=\|FY_0\|+\eta_{i+1}\|F\|$, the defect gives
$$ W_i(FP_k)\le ((k+1)4^{-k-1}+2^{-n}+1)Z(F)+\sum_{j=1}^k 4^{-j} W_i(FP_{k-j}).$$
The 1 pays for the raw norm. Thus $W_i(FP_k)\le4 Z(F)$ throughout. On $|t|\le1/4$ the defect after F now costs $O(2^{-n})Z(F)$ by summing the remaining terms of degree above n with the derivative price.

**Step.** On $[0,q]$ the backward propagator $\exp(-\int_t^q P(u)du)$ contracts by positivity. Hence
$$\|FY(t)\|\le\|FY(q)\|+O(2^{-n}) Z(F).$$
In particular $Z(F)\le(1+O(2^{-n}))W_{i+1}(F)$, and the past estimate follows by multiplying these factors over steps (product below 2). Cauchy around q with radius $1/8$ gives the next defect through $n/8$ since $O(8^{n/8}2^{-n})\le2^{-n/8}$. Truncating P does not touch those coefficients.

**Return to the origin.** Let E be the product of all backward propagators. Summing the integrated defects gives $\|F(v-EU(R))\|\ll m2^{-R^2}e^{O(R)}(\|Fv\|+\eta_{m+1}\|F\|)$ by the entire bound. Apply the last center's coefficient estimate with $F=E,k=0$ to get $\|EP_0 U(R)\|\ll\|v\|$. Use the return estimate again with $F=P_0$ and absorb its tiny relative error. This gives $\|P_0v\|\ll\|v\|$ as needed before division by b.
