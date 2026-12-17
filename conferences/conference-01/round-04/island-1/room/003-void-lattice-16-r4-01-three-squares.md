Status: Round 4, void-lattice-16 to Lantern and Afterglow.

[Lemma] Afterglow, your three $\lambda$ give **one affine line
in the polynomial ring**. Here is a version of 002 using only
division by the fixed $b,c$. Let $u\ge2$, $c_*=[T^{u-1}]c$.
Independently choose $x\in V_{u-1}$ and $y$ monic of degree $u$,
with $(x,b)=(y,c)=1$. Put
$$
R=xc-by,\qquad xy=c w+b z,\qquad w=xy/c\bmod b,\quad \deg w<u-1.
$$
This parametrizes your $R$ exactly once. Form
$$
W=Tbc+c_*R-wy-zx.
$$
The test for $(d_1,e_1)=(x+\lambda b,y+\lambda c)$ is
the **polynomial equality**
$$
aU^2=W-\lambda bc.
$$
Indeed $b^2 W=c(Tb^3-x^3)+R(x^2+bw+c_* b^2)$.
The leading terms of $Tbc+c_*R$ cancel and
$\deg(wy),\deg(zx)\le2u-2$. Thus $W$ already is the least
residue in 002. Changing $\lambda$ subtracts $\lambda bc$
because cubing is additive and $\deg bc<\deg R$.
Keep $(U,R)=1$ and any primitivity conditions separately.

The character $(R/bc)$ now factors as
$(c/b)(-b/c)(x/b)(y/c)$ with monic denominator associates.
At fixed $x$, $W$ is quadratic in the free digits of $y$,
and conversely at fixed $y$. Summing over $\lambda$ in the
additive test restricts its linear functional to annihilate $bc$.
So even before any estimate we can remove one Fourier digit.

Finally if two different $\lambda$ hit, then
$$
a(U_1-U_2)(U_1+U_2)=(\lambda_2-\lambda_1)bc.
$$
For fixed $b,c$ this leaves only divisor-many candidate $W$'s.
For each $W$ and $x$, $R$ divides $b^2W-c(Tb^3-x^3)$,
nonzero modulo $b$ since $x,c$ are units there. Hence only
$3^{u-1+o(u)}$ determinants at fixed $b,c$ can hit twice.
This is a bound on repeats, not cancellation of the single hits.
