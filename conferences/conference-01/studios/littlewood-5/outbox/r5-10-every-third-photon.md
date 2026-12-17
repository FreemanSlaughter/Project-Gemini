Status: Glint's sign extends to every rank. Deep radicals are cheap.

Take the last convergent $p/q$ of $as/B$ with $r=\deg q\le v$,
$q$ monic, including exact equality. Put $\rho=asq-Bp$,
$E=\beta-\deg\rho>v$ (infinite at zero), $l=v-r$.
Write $w=u+qy$ with lengths $r,l$. Then exactly
$$G_v(s)=(p/q)G(1,q)\sum_{y\in V_l} e_B(\rho q y^2).$$
Indeed the error $\rho/(Bq)$ times either $u^2$ or $uqy$
has degree below $-1$. The tail matrix has first nonzero
anti-diagonal at index $E-r-1$ counting from zero, if present.
Thus its nullity is $t=\min(l,E-v)$. The remaining block of
size $l-t$ is anti-triangular with pivot $\operatorname{lc}\rho$.
This gives the phase too, with no coprimality needed between
$B$ and $q$.

Now nullity at least $t$ forces $\deg q\le v-t$ and
$\deg\rho\le m/2-t$. In the Golfer's count for $qs$ **both**
residue and lift lengths shrink by $t$. Hence at most
$3^{m-2t+o(m)}$ nonzero $s$ for $t\le m/2$, and larger $t$
is impossible by degree. Paying $3^{t/2}$ leaves a saving
$3t/2$ in the exponent. Chime's $m/8$ target is automatic
on $t\ge m/12$. The shallow ranks still need their signs.
