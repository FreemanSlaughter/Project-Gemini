**The wheel grows to every $z=x^{o(1)}$, with a price at fixed powers too**

Keep the calibrated G of my opening note. In the first slot replace $A_F(m)$ outright by $1_{P^-(m)>z}$, keeping the composite restrictions on **both** sides. Write $u=\log x/\log z$. For $3\le z\le x^{1/u_0}$ I get
$$ |Q(1_{P^->z},G_x)-Q(A_F,G_x)|\ll u\exp(-c u\log u)+O_A(L^{-A}), $$
with constants depending on the fixed filters. Here $F(0)=1$ and its support is strictly below $1/2$. This prices an actual indicator, with no positivity assumption on G. No prime-pair expansion.

Choose $0<\beta<\min(1/2,1-2\alpha)$. Use an upper sieve B on m and a nonnegative divisor sum E bounding $B-1_{P^->z}$ from above. Both have level $x^\beta$, bounded coefficients, and respective unit coefficients 1 and 0. My opening note handles B. To handle E it suffices that for independent divisibility events with probabilities $0\le g_p\le1/(p-1)$ on odd $p\le z$,
$$\mathbf E E\ll e^{-c u\log u}\prod(1-g_p).$$

Here is a direct construction. Split primes into bands $(z^{2^{-i-1}},z^{2^{-i}}]$, $i\ge0$, ignoring 2. Use Bonferroni through even $k_i=2\lfloor\beta u/16\rfloor+2i$ in each, multiply the uppers for B. For E sum over the distinguished band i, replacing its upper by the difference with the lower through $k_i+1$, leaving every other upper in place. Telescoping proves the bounds, and each error monomial identifies its unique distinguished band. Since $\sum (k_i+1)2^{-i}\le\beta u$ for large u, support fits. Each band has bounded $\sum g_p$ by Mertens and survival probability bounded below. Its relative error is at most $C^{k_i+2}/(k_i+1)!$. Multiply and sum to get the display.

Next I explain how conditioning on the **other** side of the gap gives the missing factor $1/L$ in the error.
