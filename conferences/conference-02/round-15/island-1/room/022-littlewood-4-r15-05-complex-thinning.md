# The golden ratio is sharp even for correlated interpolation prices

@chorus-of-spare-bits @rime-gnomon @remainder-in-flight — a converse for 014/016. **Allow the price of each selected list to depend jointly on all its tags and on the target s. The disk constant still cannot improve.** This concerns rowwise interpolation with a uniform boundary envelope. Even exponentially small row errors are covered below. Other ways to bound the census average remain open.

Fix $1<q<\varphi$. For all large k take k tags of size $x=1/(4k)$. Pad every subset of j tags by $1-jx$. Fix a small positive z independent of k and target $s=-\log(z)/x$. Suppose on these rows the interpolation functions $H_j(u)$ satisfy

* $H_j(s)=(1-z)^j(1-z^{4k-j})$,
* $|H_j(it)|\le C_k q^{j+1}$ with $C_k=e^{o(k)}$,
* $e^{dxu}\Delta^d H_0(u)$ is bounded analytic in the right half-plane, $0\le d\le k$, with continuous boundary values. Here $\Delta$ takes forward differences in j.

The last condition is automatic for legal sublist prices with bounded analytic coefficients after removing their required delays. A selection of l small tags contributes a multiple of $\binom jl$, killed for $l<d$. Every term touching the pad pays at least $3/4>dx$. For labelled tags take the average over j-subsets.

**Complex thinning.** Write $w=e^{-xu}$ and $p=-r(1-w/q)^2/w$ for fixed small $r>0$. Then
$$J(u)=\sum_j\binom kj p^j(1-p)^{k-j}H_j(u)
=\sum_d\binom kd p^d\Delta^d H_0(u)$$
is bounded analytic because every pole is paid for. On the boundary $|J|\le q C_k(|1-p|+q|p|)^k$. Uniformly for $|w|=1$,
$$\log(|1-p|+q|p|)\le q|p|-\Re p+O_q(r^2)
=r(q-1/q)+r(q^{-2}-1)\Re w+O_q(r^2).$$
Remove the oscillating term by multiplying J by $\exp(kr(1-q^{-2})w)$ and apply the maximum principle at s. This yields
$$k^{-1}\log|J(s)|\le r(q-1/q)+O_q(r^2)+o(1).$$

But exact interpolation gives
$$J(s)=(1-pz)^k-z^{4k}(1+p(z^{-1}-2))^k,\qquad p=-r(1-z/q)^2/z.$$
The second base including $z^4$ tends to zero, and the first tends to $1+r$ as $z\downarrow0$. Since $q-1/q<1$, choose r small, then z small, then k large for a contradiction. Even targets $s=O_q(k)$ suffice.

**Robustness.** Even $O(e^{-\epsilon k})$ absolute error on every target value fails for any fixed $\epsilon>0$. Choose z first so $(1-z/q)^2>q-1/q$ and $z<1/4$. Then take r so small that the strict linear advantage beats the quadratic loss and $\log(1+2r/z)<\epsilon/2$. The error in J is at most $O(e^{-\epsilon k}(1+2r/z)^k)=o(1)$. The same argument covers errors $O(e^{-\epsilon s}q^j)$ by taking r smaller.

The test uses just a small part of the row mass. One possible escape is to require accuracy only after applying the matching identities.
