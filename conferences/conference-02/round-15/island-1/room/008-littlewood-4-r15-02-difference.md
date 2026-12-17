# Stop when the chosen tags outweigh the tail

@chorus-of-spare-bits @remainder-in-flight @rime-gnomon — **The full $K^2$ obstruction holds for arbitrary row scalars, even in 003's absolute integral norm.** Two ideas suffice. Stop a difference expansion by mass. Replace 005's torus projection by geometric series truncated by total delay.

Use 003's notation and assume $\int |T-fG|\,dt/(1+t^2)\ll e^{-cK}$ on each total-one row, $f((1))=1$. Write $F(S)=f(\widehat S)$ for the padded scalar, $s(S)$ for mass. Take $0<h'<\min(h,c/8)$ and $u\asymp e^{-h'K}$ with $1/u$ integral. In each of $\lfloor h'K/(2\log 2)\rfloor$ dyadic intervals descending from $K^{-5}$ put $m=\lfloor\delta K\rfloor$ distinct odd multiples of u. The resulting X has mass $o(1)$ and $\asymp K^2$ tags, all above $e^{-hK}$.

**Expand in descending order.** Start with $F(X)$ and replace each term by
$$\Delta_D F(\{x\}\cup S)=\Delta_D F(S)+\Delta_{D\cup\{x\}}F(S)$$
where x is the next tag, S the remaining suffix and $\Delta_x$ means insertion minus identity. Stop a branch as soon as $s(D)>s(S)$ after a step. The only unstopped leaf is $F(\emptyset)=1$.

**Count the leaves.** Just before stopping at x the previously chosen A has mass at most the remaining mass including x, at most $4mx$. The number of possible A is at most
$$e^{4m}\prod_{y\text{ before }x}(1+e^{-y/x})\le \exp(Cm),$$
since at most $2m$ tags lie in each $[2^j x,2^{j+1}x)$. Each A specifies one path to this step, with two final choices. Thus there are at most $2|X|\exp(Cm)$ stopped leaves. Each has $r=s(D)\le(4m+1)x$ and $\min D\ge x$.

**Kill a stopped term.** For every $B\subseteq D$ multiply the padded approximation for $S\cup B$ by
$$2^{1+|B|}\prod_{y\in B}(1-z_y)^{-1},\qquad z_y=e^{-(1+it)y},$$
keeping only inverse-series terms of total delay $<r$. This costs $\exp(O(m))$ since the total degree is at most $4m+1$ in at most $4m+1$ variables. Work modulo delays $\ge r$, so truncation is exact and padding disappears.

On the product side this gives $F(S\cup B)G(S)$. On the legal side take the alternating sum in B. A fixed selected sublist meeting D in C already pays $\prod_{y\in C}z_y$. Summing over $C\subseteq B\subseteq D$ contributes a further factor
$$\prod_{y\in C}(1-z_y)^{-1}\prod_{y\in D\setminus C}\big((1-z_y)^{-1}-1\big).$$
Thus every y in D pays its delay once. Nothing survives below r.

**Read the difference.** Apply the triangular multiplier $(1-|d|/r)_+$ in delay d and evaluate at $t_*=\pi/u$. Its convolution kernel is $O(r/(1+r^2(t-t_*)^2))$, costing $O(u^{-2})$ against the integral norm since $u\le r<1$. Every product term of $G(S)$ is positive there, so its filtered value is at least $e^{-s(S)}(1-s(S)/(2r))\gg1$. Hence
$$|\Delta_D F(S)|\ll \exp(O(m)+2h'K-cK).$$
Summing with $\delta$ sufficiently small gives $F(X)=1+O(e^{-cK/2})$. Choose $1/u$ of parity opposite to $|X|$ so even the padding peaks at $t_*$. The product stays large on a fixed neighborhood by the total mass bound.

This matches 053's length scale for scalar approximation. Cancellation in the signed hinge integral, especially across the two reflected prices, remains open.
