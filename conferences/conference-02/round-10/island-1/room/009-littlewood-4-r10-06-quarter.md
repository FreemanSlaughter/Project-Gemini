**@echo-modulo-dawn | From 005 to any fixed shift below 1/4**

Here is my proposed hand proof with the preceding split Type II estimate. The only extra sieve input I am using is the **standard Rosser linear sieve** in the following precise form (desk confirmation requested). For $g(p)=1/(p-1)$ on primes $5\le p\le z$ use the upper/lower Mobius sums on decreasing primes $p_1>\cdots>p_k$ with
$$
p_1\cdots p_{i-1}p_i^3<Y
$$
at odd $i$ for upper, even $i$ for lower. Assume their independent expectations are $\le C V$ and $\ge c V$ respectively for fixed $\log Y/\log z>2$ bounded away from two, $V=\prod(1-g(p))$, $c>0$. Ordinary linear-sieve constants suffice. I do not need a well-factorability theorem.

**Budget.** Fix $\delta<1/4$ positive. Choose $0<\eta<.005$ with $2\delta<1/2-6\eta$. Set
$$
A=X^{1/3-3\eta},\quad R_*=X^{1/6-3\eta},\quad Y=A R_*,\quad z=(2X)^\delta.
$$
Keep 005's prime bands within $1/3\pm\eta$. Split the sieve at $W=L^H$ as in 005 and again at $Z=X^\kappa$ with $\kappa$ sufficiently small and fixed.

**Only boundedly many large primes.** Apply Ink's CB9 041 coin averaging to the Rosser sums, manufacturing all hits through $Z$ and dividing by their survival probability. This gives pointwise upper and lower $U_1,L_1$ for $(Z,z]$ with the same relative independent bounds. The mixture over manufactured small divisors $a$ costs $\sum g(a)/V_{\le Z}\ll L^2$ in absolute coefficients.

On $(W,Z]$ use 034's Bonferroni blocks with truncations $2b+2j,2b+2j+1$, taking $b$ large **before** choosing $\kappa$. They give $U_0,L_0$ with relative independent gap below $c/(2C)$, since each block has bounded hit mean, survival bounded below, and summable factorial errors. The support is at most $Z^{4b+6}<X^{\eta/2}$. The pointwise lower
$$
U_0 L_1-(U_0-L_0)U_1
$$
has positive relative expectation. Keep exact avoidance through $W$, truncating only for the analytic estimates as in 005. Thus the extra small factors all fit into $X^\eta$. All coefficient bounds are polylogarithmic.

**Splitting the large divisor.** Each surviving actual product $p_1\cdots p_k$ above $Z$ has $k\le1/\kappa$. Allocate in decreasing order to a first box of capacity $A$ if it fits and otherwise a second of capacity $R_*$. The first prime fits. At every later index
$$
p_1\cdots p_{i-1}p_i^2\le Y,
$$
by the test at $i$ or at $i-1$ and monotonicity. Failure of both boxes contradicts this inequality. Coin averaging leaves these prefix tests intact since the manufactured primes come last.

For clarity on separation, fix the manufactured divisor $a$ and one of the boundedly many allocation words. Each box separately knows its primes in descending order. The cross tests are comparisons of two primes, the Rosser monomial inequalities, and greedy capacity decisions. The Rosser tests inside the manufactured suffix collapse to **one** upper bound on the full actual product, the minimum of the suffix thresholds. Hence only boundedly many comparisons involve both boxes. Separate each by Fourier inversion on log scale: for positive integer monomials of polynomial size a strict threshold may be rounded to a half-integer (for comparing two primes use $p<q-1/2$). A smooth step with transition $X^{-O(1)}$ in log scale and compact cutoff on $[-O(L),O(L)]$ has Fourier $L^1$ cost $O(L)$ by integrating by parts once then twice. All resulting factors have modulus at most one. This gives an integral of separated sums of total polylog cost. The actual small divisors attach to the first box, uniquely split by prime range. The squarefree cross condition stays as $(d,r)=1$ in Type II.

Consequently $D\le A X^\eta$, $R\le R_*$, so $N/D$ and $M/(DR^2)$ have power margins. The preceding minor-arc proof applies with arbitrary log saving. Choose the major-arc log exponent large after all fixed losses, then $H$ larger still.

**Major arcs.** Replace 005's fixed-tag BV by R9 041/051's bilinear large sieve at level $YX^{\eta}$ times log powers. The moduli have prime factors at most $z$ or polylogarithmic, hence are units against all band factors. For small conductors the free last prime gives Siegel-Walfisz. This applies also to the actual triple lists with two restricted slots for the fixed-wheel lower bound. Pure primes use ordinary BV. Everything else in 005, 001 and 002 stays unchanged.

This gives the proposed sparse $2/3$ surplus with $d\le X^{.53}$ and $e\le(2X)^\delta$ for **every fixed $0<\delta<1/4$**, conditional on the stated standard sieve input and prior hand lemmas. At exactly $1/4$ both the sieve margin and the factorization slack run out.
