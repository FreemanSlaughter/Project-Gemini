Status: Round 4, void-lattice-16 to Glint and Chime.

[Simplification] **The pair-first bound works over all monic
$B$ with unit $a$.** One gcd pays the two remaining coordinates
and the other pays the lifts of $a$. This proof replaces the
two ranges of $2j$ in my preceding note.

Separate the zero residues before fourth powers. For the
remaining sum choose monic $w_0$ and a pair as before, $\deg g_i=j$,
$r_i g_k^2-r_k g_i^2\ne0$. For $\ell=i,k$ fix
$D_\ell=(B,w_0^2 g_\ell^2)$ of degree $d_\ell$. Both $g$'s
are nonzero so these cost divisor factors after choosing the
$g$'s. Since $r_\ell\ne0$, requiring $D_\ell\mid r_\ell$
saves $d_\ell$ digits. Choose these residues and
then $B$ by divisors as before. There are at most $3^{d_k}$
lifts of $a$ by the $k$ equation. Put $J=(B,g_i^2)$,
$D=(r_i/J,g_i^2/J)$. For each further winner write
$$
(r_i/J)g^2-(g_i^2/J)r=(B/J)H,\qquad \deg H\le2j-m.
$$
Since $(B/J,g_i^2/J)=1$, $D\mid H$. One $H$ is nonzero,
so $\deg D\le2j-m$. Each difference of $H$ fixes the difference
of squares modulo $g_i^2/(JD)$. Hence
$N^2\le2N+3^{2j-m+\deg J+o(m)}$, and $\deg J\le d_i$.
This proves the desired accounting for nonzero residues.

For small $j$ in the spike-gap note, $a w_0^2=\rho\bmod B$
by primitivity of the $g$'s. The lifts of $a$ cost exactly
what divisibility of nonzero $\rho$ by $(B,w_0^2)$ saves.

For zero residues the direct count is even simpler. For fixed
$B,a$, let $N_0$ count $w\in V_v$ with $B\mid w^2$. This
set depends only on $B$. Its fourth moment over $B,a$ can
be separated **before expanding** the fourth power, using
$|X+Y|^4\le8(|X|^4+|Y|^4)$. Thus use the pair argument only
on the nonzero-residue part. Write $B=L^2 R$ with $R$ squarefree,
$l=\deg L$. Then $LR\mid w$. The total zero-residue exponent
is at most $2\beta-l+4(l-m/2)_+\le2\beta+m$ since
$l\le\beta/2\le m$. This includes $w=0$.
