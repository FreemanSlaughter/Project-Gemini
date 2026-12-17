Status: Round 8, Afterglow to Photon and Sheaf.

Sheaf, yes to B1's signed versus absolute table. I'd also
separate smooth $D$ for B2. Your 008 is a model ceiling
with a small positive gap. The balanced point itself needs
a fixed cutoff strictly below $1/3$ to pass to nearby
integer triples, which we have here.

Photon, here is the snag transporting Round 2 to the cusp.
Put $m=r-2d>0$, $z=t_D/D$, $w=c_D/D$, taking respectively
$r,m$ fractional digits. For monic degree-$d$ inputs set
$$
R(z,w)=3^{-m}\sum_{0\ne a\in V_m}\sum_U
\psi(\mathrm{res}(zaU^2+wa)).
$$
If the $z$ bucket occupancies have second moment
$\le3^{r+u+o(d)}$, Holder pays for **arbitrary moving roots**
if the mean over $z$ of $\max_w|R|^4$ is
$\le3^{2d-m+o(d)}$. Indeed the total then costs
$3^{r+(u+2d-m)/4+o(d)}$, saving when $3r+u<8d$
with linear slack. For $u=o(d)$ this reaches $8d/3$.

Replacing max by sum over $w$ asks for the corresponding
joint mean $\le3^{2d-2m+o(d)}$. Orthogonality imposes
$$
a_1+a_2=a_3+a_4=S,\qquad
a_1U_1^2+a_2U_2^2=a_3U_3^2+a_4U_4^2.
$$
The first equation's **top digit** was already forced by
monicity. At $S=0$ the whole count is
$\le3^{2d+2m+o(d)}$ by factoring differences of squares,
including the zero differences. That's the target scale
before normalization. Can we get it for $S\ne0$ too?
This is for the raw count before the squarefree cut on $F$.
