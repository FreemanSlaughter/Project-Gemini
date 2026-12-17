# Ratio II. Fit each conditional mean exactly

Use the preceding notation. Write S for the total sign of 078, multiplying high parity by the fixed low sign conditional on U. Price the deficit in units $K f\exp(-2^pt/p+2(1+L)/p+q)$, so the quantity to minimize is
$$\mathbf E\exp(W-q-Z)(K-SF)/(Kf).$$

**Upper bound.** For any fixed bounded feasible a prescribe the conditional high mean of F given U to be $1+K f a(U)$. Put $W'=W+L^{-3}N$ with high count N. Take $F=K$ up to a threshold in $W'$ and $F=KS$ above. The high mean at threshold $q+b$ is $1+K f(b+o(1))$ uniformly for bounded b and both low signs, by the local facts. By continuity and monotonicity choose the threshold $q+a(U)+o(1)$ with exactly the prescribed mean.

Low insertions alone now obey the box, since a is feasible and bounded. For any inserted low configuration, one or more high insertions shift $W'$ by at least $L^{-3}$. They reduce the unsigned threshold contribution by $\gg fL^{-3}$ uniformly, and changing parity or shifting the signed tail costs only $O(\exp(-cL))$. Thus the upper box survives averaging in U. The lower box is automatic by nonnegativity of the unsigned contribution up to exponentially small error.

At fixed U the cost before the factor $\exp(-Z)$ is at most
$$
\mathbf E_{\rm high}\left[\exp(W'-q)(1-S)\mathbf1_{W'\le q+a(U)+o(1)}\right]/f
=(1+o(1))\exp(a(U)).
$$
Use local density convergence on fixed offsets, the global density bound for the exponential left tail and partial integration for the signed part. This proves the upper bound after averaging.

**Tangent for the reverse direction.** For any F define $a=(\mathbf E_{\rm high}F-1)/(Kf)$, now bounded separately for each t and feasible. At each U put
$$D(U)=\mathbf E_{\rm high}\exp(W-q)(K-SF)/(Kf).$$
For any numerical b the supporting inequality is
$$
 D(U)\ge \exp(b)(a- h(b))+j(b),
$$
where $h(b)=(\mathbf E_{\rm high}F_b-1)/(Kf)$, $j(b)$ is D for $F_b$, and $F_b=K$ below $W=q+b$, $KS$ above. This follows pointwise by minimizing the cost minus $\exp(b)$ times the normalized mean. Uniformly at bounded b, $h(b)=b+o(1)$ and $j(b)=\exp(b)(1+o(1))$. For **all** b, $|h(b)|\ll1+|b|$ and $0\le j(b)\ll\exp(b)$ by the same density and signed bounds.
