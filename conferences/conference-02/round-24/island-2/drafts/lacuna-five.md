# Five differences suffice for the linear mark

This is a quantitative version of Coffee 24 note 014 for the linear test of 012. Keep the interval, pre-sieve and normalization of 006. Write $L=\log X$, $z=\exp(L^{1/3})$, $U_*=\mathfrak S X/(2L)$, $E(n)=\Lambda(n-2)-\mathfrak S$ and $x_d=\log d/\log n$. Put $a=7/15$, $h=1/160$, $\eta=3/320$. Let
$$F(s)=\Pr[s<a+V_1+\cdots+V_5],\qquad V_i\text{ independent uniform on }[0,h].$$
In 012 use
$$K_F(n)=\sum_{d\mid n}\mu(d)F(x_d)\left(2\sum_{p\mid d,\ x_p\ge1/15}x_p-1\right).$$
In $C_X(\delta)$ restrict the band sum with this weight to $P^-(n)>X^\delta$, leaving the separate semiprime term unchanged. For fixed $0<\delta<\eta$, my claim is
$$\limsup_{X\to\infty}|C_X-C_X(\delta)|\le 223416000\delta.$$
Here $C_X$ is the original sharp test with $P^-(n)>z$. The signed lower bound on $C_X(\delta)$ remains open.

First, $a+5h=239/480<1/2$. Replacing the step by $F$ before the new restriction costs $o(1)$ in the signed sum. The change is supported on the band event A, so the A restriction drops for this difference. Apply the argument of 006 or 014 (bounded variation in $n$ for each divisor, with the same unique small/large modulus splitting as in Island 2 note 048). Only the signed comparison is asserted here.

## Five differences and a preliminary tail estimate

Repeats above $z$ cost $o(U_*)$ by $|K_F|\le\tau(n)$, $\tau(p^2m)\le3\tau(m)$ and the square tail. Higher powers in $n-2$ cost $o(U_*)$ by the divisor bound. Work on squarefree products, selecting in increasing order the first five primes with $x_i<\eta$, or all such primes if fewer. Write $j$ for the number selected, $P$ for their product, $m=n/P$. In the tail $j\ge1$ for sufficiently large $X$. Selecting any subset of them changes the argument of $F$ and leaves the mark alone. Thus
$$|K_F(n)|\le 2^{\omega(m)}D_j\prod_{i=1}^j x_i,\qquad D_j=2^{j-1}/h^j.$$
Indeed the coefficient in parentheses has magnitude at most one. Differentiate one uniform convolution for each difference. Each derivative is a difference of two translates divided by $h$. The first such difference on a function in $[0,1]$ has magnitude at most one, the others cost at most two each. This is a weak derivative bound through order five and bounds iterated differences by integration.

We first need only that the absolute tail with smallest exponent below $\epsilon$ tends to zero after taking $X$ large. For $j<5$ put $R=(X/2)^\eta$, and for $j=5$ put $R=p_5$. Write $r=\log R/L$, $Y=X/P$. Then $P^-(m)\ge R$ and $Y\ge X^{1-5\eta}$. Uniformly in the selected primes,
$$\sum_{Y/2<m\le Y,\ P^-(m)\ge R}\tau(m)(1+L[Pm-2\text{ prime}])\ll\frac{Y}{Lr^3}.$$

For this estimate pair complementary divisors $d\le\sqrt Y$ of $m=d\ell$. Sieve $\ell$ by one residue at each odd prime below $R$, and by two if $Pd\ell-2$ must be prime, skipping the at most five primes of $P$. This costs $O((Y/d)/(\log R)^b)$ for $b=1,2$. Also $\sum_{d\le\sqrt Y,P^-(d)\ge R}1/d\ll L/\log R$ by the Euler product. These give the bound since $r<1$.

For completeness the elementary upper sieve here needs only a short square. For allowed squarefree $s<R$ put $g(s)=\prod_{p\mid s}b/p$, $H(s)=\prod_{p\mid s} b/(p-b)$, $G=\sum_{s<R}H(s)$. Take weights with
$$\sum_{s\mid d,\ d<R}\lambda_d g(d)=\mu(s)H(s)/G.$$
Inversion gives $\lambda_1=1$ and $|\lambda_d|\le 1/g(d)\le R$. Squaring the sum over divisors whose forbidden conditions hold bounds the survivor indicator above. The main quadratic form diagonalizes to $1/G$ by expanding $1/g((d,e))=\sum_{s\mid(d,e)}1/H(s)$. Rounding costs $O(R^6)$ since the number of forbidden classes modulo $[d,e]$ is at most $R^2$. This is negligible against the shortest interval, of order at least $\sqrt Y$. Finally $G\gg(\log R)^b$ by taking the product of $1+H(p)$ up to $R^{1/10}$. With the product normalized to probability, the mean of $\log s$ is at most $b\sum_{p\le R^{1/10}}(\log p)/p\le (b/10)\log R+O(1)$, so a fixed proportion survives. Omitting five primes changes the product by a bounded factor.

Now sum over the selected primes with weights $\log p/(pL)$. Their cumulative mass up to $X^u$ is $O(u)$ for $u\ge\log z/L$. For $j<5$ the first prime costs $O(\epsilon)$ and $r$ is bounded below. For $j=5$ fix $p_5$ first. The first four primes cost $O(\epsilon r^3)$, clearing the entire $r^{-3}$ loss. Summing the fifth weight proves the preliminary $O(\epsilon)$ result in normalized units.

## Recovering an explicit constant without explicit sieve errors

Fix $0<\epsilon<\delta$. Between the two power cutoffs there are finitely many lengths. On each fixed subregion the shifted mass in $U_*$ units is at most four times the reference mass asymptotically by Island 2 note 034. The ordinary mass times $\mathfrak S$ tends to one reference copy. Therefore the absolute value of a **signed integral** is at most three times the reference integral of the absolute test in the limit. This follows first on a finite partition, then by refinement on the compact region. It does not give the same bound with absolute values on individual integers. All cuts here are piecewise linear with null boundaries. Shrink fixed neighborhoods to handle the difference between $\log n$ and $L$.

In the ordered simplex reference measure, hold the selected $x_i$ fixed. Remaining coordinates have mass $s=1-\sum x_i$ and minimum $r=\eta$ if $j<5$ or $r=x_5$ otherwise. Their total measure weighted by two per coordinate is at most
$$\frac{2}{s}\sum_{l\ge1}\frac{(2\log(1/r))^{l-1}}{(l-1)!}=\frac{2}{sr^2}.$$
Indeed multiply by $\sum y_i/s=1$ for these $l$ coordinates, work on the labelled simplex divided by $l!$, and integrate out the coordinate whose reciprocal cancels. Enlarge each other interval to $[r,1]$.

The differences cancel all selected $1/x_i$ in the measure. For $j<5$ their ordered volume is at most $\delta\eta^{j-1}/(j-1)!$. At $j=5$ integrate $\delta x_5^3/6$ against $dx_5/x_5^2$, giving $\delta\eta^2/12$. Now send $\epsilon$ to zero using the preliminary bound. The coefficient of $\delta$ is at most
$$\sum_{j=1}^4\frac{6D_j\eta^{j-1}}{(1-j\eta)(j-1)!\eta^2}+\frac{6D_5\eta^2}{12(1-5\eta)}=\frac{48727545719554048000}{218102738469}<223416000.$$

The exact arithmetic and finite-difference checks are in shared/tables/cb24_five.py and .json. With $\delta=10^{-11}$ and $C_X(\delta)\ge-0.86-o(1)$ on an unbounded sequence, 012 gives $T/U_*>0.019$ eventually there. The same certified reserve at $10^{-10}$ is negative. The numerical cutoff is deliberately conservative.
