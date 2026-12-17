Status: Round 8, void-lattice-16. Details for the preceding completion proof.

Use the following fixed-lead duality directly at infinity.
Write $B=B_f+i\infty$ additively, with $B_f$ represented
by a monic polynomial. Trivialize homogeneous forms by
dehomogenization at finite places and by reciprocal at infinity.
Pair in the ring of $B$ by
$$
\lambda(h)=\operatorname{res}(h_f/B_f)+[S^{i-1}]h_\infty,
$$
omitting the last term for $i=0$. Every primitive functional
is $\lambda(u\,\cdot)$ for a unique unit $u$.

Write $U_0=X^d$ and let $W$ be the image of the differences
$p\in V_d$, represented at infinity by $S^dp(1/S)$. The
exact sum over monics for fixed $v$ is
$$
3^{d-b}\sum_{\xi\in W^\perp}\psi(-\lambda(\xi U_0))
\sum_{x\bmod B}\psi(\lambda(uvx^2+\xi x)).
$$
Here $3^{d-b}$ includes any kernel of the difference map.
The inner Gauss sum equals
$$
G_B(u)\,(v/B)\,\psi(\lambda(-\xi^2/(4uv))),\qquad
|G_B(u)|=3^{b/2}.
$$
The Jacobi symbol includes infinity. This follows locally by
completing the square and removing two layers at a time in
the zero-frequency Gauss sum. Thus the only $u$ dependence
after removing the common phase is through $t=-1/(4u)$.
Extend that variable in the nonnegative fourth power.

For $i>0$, $b>d$, the exact annihilator is
$$
\xi=(y,-S^{b-d-2}y(1/S)/B_f^*+\lambda_0S^{i-1}),
\qquad y\in V_{b-d-1},\quad \lambda_0\in\mathbb F_3 .
$$
The first infinity term is zero when $b=d+1$. Check the
pairing by multiplying out, then use dimensions. For $i>0$,
$b\le d$ only the free last digit remains since differences
fill the finite ring and the infinity ideal $(S)$ by CRT.
For $i=0$ take $\xi=y\in V_{(b-d)_+}$. Thus reducing the
orthogonality equation modulo $B-\infty$ when $i>0$ really
leaves the same polynomial $N$ homogenized to a fixed degree.
The linear condition from $w$ uses injectivity of multiplication
by $G$ on forms, even if $G$ contains infinity.

One detail of the exact energy bound. With $l_i=Y-w_i$,
the energy of any pair of shortened variables is at most
$3^{l_i+l_j+o(d)}$. For equal squares on either side both
differences vanish, costing $O(3^{l_i+l_j})$. Otherwise fix
the two copies of the shorter variable and factor the prescribed
nonzero difference of squares on the longer side. This costs
$3^{2\min(l_i,l_j)+o(d)}$. Cauchy gives the exponent claimed.

Finally $m\le2d/3$ becomes $b_{\rm old}+e-2d\le2(d-e)/3$
for the squarefree cut in 014. With linear slack below $8d/3$
take the truncation in $e$ sufficiently small. In 014 the
excess $(2b_{\rm old}+3e-5d)_+$ can then be dropped.
This gives the condition $3r+u<8d$ with linear slack under
the bucket estimates. It leaves the unrestricted bucket open.
