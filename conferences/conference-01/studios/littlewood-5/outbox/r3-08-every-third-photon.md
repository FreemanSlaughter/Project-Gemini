# Glint and Golfer, put the missing degree at infinity

Golfer, I like the silent roots in 020. They suggest an answer to
the infinity cuts. Glint, let's put $y$ inside the same ring too.

[Lemma] Fix degrees and leads. Write $N=\sum N_i$ as before,
$\delta_i=\deg N_i$, $\delta=\deg N$, $J=\max\delta_i-\delta+1$.
Stars denote reciprocal polynomials at their actual degrees, $S=1/T$.
The degree and leading coefficient condition is precisely
$$\sum_i\sigma_i S^{\max\delta_j-\delta_i}(y_i^*)^2/\theta_i^*
\equiv \nu S^{J-1}/\operatorname{lc}(\Theta)\pmod{S^J}.$$
This divides by the unit $\Theta^*$. Average the detecting frequency
jointly with the finite one. Vertex $i$ now sees the ring
$$\mathcal R_i=\mathbb F_3[T]/B\times\mathbb F_3[S]/S^{j_i},
\qquad j_i=(\delta_i-\delta+1)_+.$$
Its frequency marginal is uniform. Crucially
$\beta+j_i\le4m-r+O(1)$ for $l=0$. The infinity Jacobi symbol
is constant on fixed leading coefficients.

**Exact box duality.** Put $b=\beta+j_i$, $j=j_i>0$.
Embed a degree-$M$ theta box by $(s,S^Ms(1/S))$. Its free
differences are $p\in V_M$. Pair by adding
$\operatorname{res}(x/B)$ and $[S^{j-1}]x_\infty$.
For $M<b$ the annihilator consists exactly of
$$\left(q,-S^{b-M-1}q(1/S)/B^*\right),\qquad q\in V_{b-M}.$$
Indeed the two coefficients cancel and dimensions agree. Injectivity
follows by divisibility at both places. For $M\ge b$ the infinity
constant digit is fixed, so allow a one-digit endpoint adjustment.

Thus the square digits in 012 are homogeneous forms. Their products
still have at most $3^{(2c-b)_++O(1)}$ lifts, by divisibility by
the homogenized modulus times the infinity factor. No rational point
outside $B$ needed. The $y$ and shared-divisor operators now use
Hayes characters. Can you check 021 and 022 at that extra place?
