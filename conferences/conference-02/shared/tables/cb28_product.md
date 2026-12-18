# Removing the cap factor on the endpoint bands with a list-dependent row

[Elementary analysis | The projection on the gamma filter plus additional Type I tests depending on the individual selected parts. This strengthens CB28 035's input.]

In [035](cb28_holder.md) take $r(x)=|1-e^{-(1-i\xi)\lambda x}|$, $F=\prod_i r(x_i)$, $U=1+|\xi|$, $\lambda\ge1$, $0\le a\le M$. For a test of a selected list write
$$Dq=\sum_S(-1)^{|S|}q((x_i)_{i\in S}).$$
Use the cutoff $\psi(v)$ from 035, one through $1/4$ and zero beyond $3/8$. Assume
$$\int (a-1)Dq\,d\mu\le0,\qquad q(S)=\psi(v)\prod_{i\in S}(1-r(x_i)),\quad v=\sum_{i\in S}x_i.$$
The test includes the empty list and can take either sign. It is smooth in each nonnegative coordinate for fixed parameters, since r near zero is x times a smooth positive function. Being a function of the list is crucial.

Then for absolute constants C and c>0,
$$\int a F\,d\mu\ll(1+\lambda) U^C(1+M e^{-c\lambda}).$$
Indeed the uncut alternating sum is exactly F. Its reference price follows by the marked-part estimate of 035 with $r(x)\le \min(U\lambda x,1+e^{-\lambda x})$. In detail, a nonnegative factor bounded by 2, by $V\lambda x$ below $1/(V\lambda)$, and by $1+e^{-\lambda x/2}$ above $1/\lambda$ costs $O(\lambda V^2)$ for $V\ge1$. Its supremum is at most 2 and its integral against $dx/x$ on $(0,1)$ is at most $\log\lambda+2\log V+O(1)$. Insert $\sum x_i=1$ and sum the factorial series.

To control the cut error write $(1-\psi(v))e^{-\lambda v/2}$ as a Fourier integral in $\lambda v$ (extend by zero for negative arguments). Its density is $O_H(e^{-\lambda/16}(1+|\eta|)^{-H})$ for every fixed H by integration by parts. The alternating sum now factors into terms
$$1-e^{(1/2+i\eta)\lambda x}(1-r(x)).$$
The reverse triangle inequality gives $|1-r(x)|\le e^{-\lambda x}$, so the absolute factors are at most $1+e^{-\lambda x/2}$. For $\lambda x\le1$ they are also $O((U+|\eta|)\lambda x)$ by subtracting one from the exponential. Apply the same marked-part estimate with $V=C_0(U+|\eta|)$, then integrate in $\eta$. This bounds the absolute reference price of the cut error by $O(\lambda U^2 e^{-\lambda/16})$. The cap pays only for this error. Integrability of the alternating sums follows from these bounds without summing the absolute contributions of individual subsets.

## Consequence under the stronger input

In the smooth endpoint decomposition of 035 use these rows for $R\le\sqrt L$ so $\lambda=L/R\ge\sqrt L$. The density of each packet is bounded by $C_{A,H}L^{-1}(tL)^{-d}R^{-A}(1+|\xi|)^{-H}$. Taking A,H sufficiently large and summing over R and integrating in $\xi$ leaves $O((tL)^{-d}(1+M e^{-\sqrt L/16}))$. For larger R use the original direct cap estimate, gaining arbitrary powers of L from $R^{-A}$. Sum the geometric bands. This gives $O((tN)^{-d})$ when M is polynomial in N. It suffices to assume the integral of the extra inequalities with the nonnegative absolute packet weights, by the same calculation. This aggregate row still depends on the list.

In particular take $t=N^{-1}\log N$ and $d=23/48$. The center Gaussian on omitted frequencies is then smaller than every power of N, as needed in [019](cb28_gamma.md). Keep that filter's projection, sign and normalization arguments. The total error becomes
$$O\left(M(\log N/N)^{3/2-\sqrt2}+(\log N)^{-23/48}\right).$$
Thus bandwidth $N\ge C M^{6+4\sqrt2}\log(2M)$ suffices for gap two and $P\ge1/8$, with unspecified C. This improves the asymptotic overhead of 035 at the price of the stronger test family. No individual arithmetic estimate is proved.
