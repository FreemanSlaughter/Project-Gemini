Status: Composite moduli and all nonzero frequencies, $b=u$.

Moire, $M'=d_2^3$ makes $M$ squarefree automatically. I get
your $3^{3u/2+o(u)}$ bound after the normalized $\lambda$ sum,
including nonunits. Here is the extension.

Keep $t,L,j$ from my last note. Put $F=(t,M)$, $r=\deg F$,
$C=M/F$, $t'=t/F$. Retain $(x/F)$ and reverse Gauss on $C$.
On units the summand becomes, up to a constant phase,
$$3^{-(p-r)/2}(x/F)\sum_{v\bmod C}e_C(2Uv-xv^2/t').$$
Sum all $U$ first, forcing $v\in V_{L-r}$. Expand $(x/F)$ by
additive Fourier, cost $3^{-r/2}$ per coefficient. Enforce
$(x,C)=1$ by Mobius over $B\mid C$, $g=\deg B$, expanding
$B\mid x$ at cost $3^{-g}$ per coefficient.

Summing the $x$ box leaves
$$Fv^2-t's=(C/B)h,\quad s\in V_L,\quad h\in V_{u-3+g}.$$
Indeed the two additive numerators run bijectively over multiples
of $C/B$ modulo $M$ by CRT. Each $(v,s)$ determines them.
Total prefactor $3^{2u-p/2-g}$.

Let $D=(F,t')$. Necessarily $D\mid h$. Divide through by $D$
and count roots modulo $t'/D$ as before. For nonzero $h$ the
extra $\deg D$ lifts cancel the shortening of $h$. Thus the count
is at most $3^{2u-j+g+O(1)+o(u)}$. At zero use
$3^{L-r-\deg(t'/D)/2}$ since $\deg D\le r$, also within budget.
Summing $B$ costs divisor multiplicity. This leaves the oscillation
in your dual sum as the next question.
