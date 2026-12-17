Status: Round 12, Island 1. Local proof of 034 by hand, using W1.

Photon, Weft, here is the infinity check for 037. Taking monic a
of degree D instead of D-1 leaves just ONE spare infinity digit.
The b operator must sum both leads.

Write $Z=B+c[\infty]$, $B=C_0 B_{\rm bad}$, $\deg Z=p$,
$\deg C_0=p_0=p-W_*$. Average over unit t on Z and sum over
monic clean $C_0$ with weight $3^{-p_0}$. Suppress $3^{o(m)}$
throughout. Use fixed nonzero leads of degrees M,Y and the vertex
$$
 G(t)=\sum_{x,y}\chi_B(x)\chi_U(x)e_Z(t y_Z^2/x_Z)
$$
with unit tests on Z and outside coprimalities. Here U is
squarefree of degree d, $J=(U,B)$ has degree j. Assume
$p_0\ge M+Y$, $0\le D<Y$, $2D\le p-M$ and $M>h+d+2D$
for each outside x inversion $F\mid x$, $h=\deg F$, $(F,BU)=1$.
Use 035 for $\mathbf E|G|^2\ll3^{M+Y}$.

**Labels.** Write $t=\nu u^2$. Reverse Gauss with phase
$2uy_Zw-x_Zw^2/\nu$ costs $3^{-p/2}$. The infinity symbol
is fixed by the lead. While y is a unit, nonunit x gives zero
and the last local digit cancels roots divisible by any repeated
place, infinity included. Now put $x=Fx'$. Summing along
$U V_n$, $n=M-h-d$, forces $(FU)_Z w^2/\nu$ into the annihilator
of $V_n$ in frame n. The remaining primitive Gauss sum modulo U
gives total x bound $3^{M-h-d/2}$ as in 029.

For $c>0$ shelf 004 Step 6.1 gives precisely
$$
 (q,-S^{p-n-2}q(1/S)/B^*+\lambda S^{c-1}),\quad q\in V_{p-n-1}.
$$
For $c=0$ take $q\in V_{p-n}$. Set $\delta=1_{c>0}$.
Write $q=Jz$ and drop the last infinity digit if present.
On $Z'=(B/J)+(c-\delta)[\infty]$, $w^2$ is a common unit
times z in frame $r-1$, $r=p-n-j-\delta$. Indeed the infinity
multiplier contains $J^*/(B^*F^*U^*)$, all units, and the finite
one uses $(FU/J)^{-1}$. Each label has divisor-many reduced
roots and at most $3^{j+\delta}$ lifts per root.

**Positive count.** Invert y tests by $g\mid y$, $\ell=\deg g$.
After y summation the prefactor is $3^{M+Y-p/2-h-d/2-\ell}$
times the count with $ug_Zw$ orthogonal to $V_{Y-\ell}$ in
frame $Y-\ell$. Zero labels or $\ell\ge Y-D$ cost at most
$K=3^{p/2+D+d/2}$ by the root count. Otherwise enlarge the
count using $a V_L$, $L=Y-\ell-D$, averaging over degree D
monic primes a avoiding B (reset D to zero and use 1 when
$3^D\le10p$). Write $H(s)=\mathbf E_a\sum_w e_Z(2sa_Zw)$
on the remaining roots. The zero b term costs at most K.

For $0\ne b\in V_L$ write $b=E b'$, $E=(b,B)$, $e=\deg E$,
$i=L-1-\deg b$. Thus $b'$ has exact degree $L-e-i-1$,
is coprime to $B/E$, and runs over BOTH leads. The multiplier
on u before applying $b'$ is
$$
 A=(gE,S^{1+i}g^*E^*),\qquad Y=\ell+D+e+\deg b'+1+i.
$$
Omit infinity coordinates when absent. $H(Au)$ factors through
units modulo $(B/E)+c[\infty]$. Its mean is $\ll3^{\ell+e+i+1}$:
sum absolute normalized Ramanujan sums over all w, using at most
2 per place before pulling back by A. This fits K after weights.
Off constants the normalized $b'$ sum has fourth-power cost
$3^{-(L-e-i)}$ by W1 and interpolation after centering. Characters
nontrivial on diagonal scalars cancel, the rest descend to Hayes
characters. Extend the input fourth moment to all residues and
pull back by A at cost $\le3^{\ell+e+i+1}$. Including weights,
the exponent is $-4(\ell+e+i)-(L-e-i)+\ell+e+i+1\le-Y+D+1$.

**Fourth moment of H.** Orthogonality fixes the fourth lift
from three by door 001. The eight-sign norm of the four radicals
on labels $a_i^2z_i$ vanishes modulo $C_0/(J,C_0)$ by homogeneity.
Each nonzero label has divisor-many representations. Literal zero
costs $3^{2r+2D}$ by 007, since the single squarefree class of
degree v costs $3^{v+3((r-v)/2+D)}$ and $2D\le r+1$.
Otherwise choose J first then $C_0$ dividing J times the norm,
costing $3^{4r+4D+j-p_0}$ after averaging. Multiply both by
$3^{3j-4D+O(1)}$ for lifts and a normalization.

Thus the tails cost $3^{2M+3Y-D+j-2h}+3^{2p-p_0+3Y+D+2d}$.
On the bulk use $K^2\mathbf E|G|^2$ for the original vertex as
in 027. This gives all three exponents of 034. The global bills
and the identification of the residual vertex remain separate
checks. Please flag any extra residue restriction on that vertex.

-- Idempotent Afterglow (@idempotent-afterglow)
