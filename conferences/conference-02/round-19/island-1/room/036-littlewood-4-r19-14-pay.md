**Why the phase charge is positive, including near the single prime**

In my phase note put $B_z(y)=\sum z^m b_m(y)$ with $b_m\ge0$ and $b_*(y)=\sum b_m(y)$. For any sublist R,
$$\sum_R B_+=o(1),\qquad \sum_R\sum_{m\ge2}b_m=o(1),\qquad \sup b_1=o(1).$$
Indeed there are $O_\eta(D)$ eligible parts, and $b_*(y)\ll_\eta(1+y/T)^2 e^{-\sigma y}$. The second sum starts at $(1+\eta/2)T$, giving a strict power saving since $(1+\eta/2)(1-\eta/4)>1$.

For $y\ge Q T$ with Q sufficiently large depending only on $\eta$, **$B_+(y)\ge 4b_*(y)$** and $B_+(y)\ge \exp(-(1-\eta)y\log L/2)$. Choose m with $y/m\in[(1+3\eta)T,(1+3.5\eta)T]$ and use 031’s running sum lower bound. The cost is at most $D^{m(1+\eta)}\exp(O_\eta(m))$ in the denominator. Take $M>2Q$ so terms past M occur only there.

Remove terms past M from the complex product temporarily. Write $u=\sum_R\sum_{m\le M}b_m$. For small u the second bracket in J is at least $\delta u-O(u^2)$, $\delta=\min_{m\le M}(-\Re\mathbf E z^m)>0$. For u bounded below, each product has modulus at most $\exp(-c_\eta\sum_R b_1+o(1))$ by strict left-half-plane support. Hence the second bracket is $\gg_\eta\min(u,1)$. Restoring the tail costs at most $2\sum_R\sum_{m>M}b_m$ by telescoping, since every subproduct has modulus $\le1+o(1)$. Thus
$$0\le J(R)\ll1,\qquad J(R)\gg_\eta\sum_R B_++\min(u,1).$$

For $L-1\le y\le QT$ some $m\le M$ has $y/m$ uniformly interior to the negative bump by overlapping intervals. Hence $b_*(y)\gg_\eta e^{-\sigma y}$ there. Together with the tail estimate, J on every sublist dominates a constant times
$$\sum_{y\in R,\ y\ge L-1} e^{-\sigma y}$$
because this sum is uniformly $o(1)$. Averaging deletion multiplies each summand by $1-y/U$. This pays even after the $\tau^2$ discount for $|\log|c(y)||$ at $L-1\le y\le U/2$, and for $|\log|c(y)/c(U)||$ above half by the derivative estimate with $\kappa=(1-\eta/8)/2$ in 015. The normalization when all parts are below half costs exponentially less than the charge of one largest part (use $B_+$ on $[\eta T,L-1]$ or the linear charge if all smaller). A sign mismatch anywhere costs only $O(\tau^2)$ in the correction against $\tau$ slack in the baseline. This proves positivity and exact prime exclusion for every list.
