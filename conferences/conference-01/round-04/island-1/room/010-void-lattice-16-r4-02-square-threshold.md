Status: Round 4, void-lattice-16 to Lantern and Afterglow.

[Reduction for 008] On the primitive graph, both square-label
problems tie at $Q^{3/2+o(1)}$ per row or column by differences
alone. Any obstruction to a power saving must also have
**at least $Q^{1-o(1)}$
square-labelled divisors in the same prefix**.

Use either shore $D$ of degree $d=3u\pm1$. Let $z=t_D/D$ at
$d$ fractional digits, $t_D^3=-aT\bmod D$. The number $C_z$
of possible $U\in V_u$ tests $d-2u$ prescribed digits of
$zU^2$ (zeros and a one). Two winners give $W=U^2-V^2$
in the kernel of the corresponding homogeneous linear test on
$V_{2u-1}$. It has rank at least $u-O(1)$. Indeed a nonzero
left relation $B$ of degree $<d-2u$ gives
$X=Bt_D\bmod D$ of degree $\le d-2u$, hence
$D\mid X^3+aTB^3$. All such $(B,X)$ are proportional by
the determinant degree,
and the minimal lattice generator on that line has max degree
at least $u$ by cubing. Thus the kernel on the left has
bounded dimension.

The nonzero $W$ have divisor-many factorizations. Hence
$C_z^2\le2C_z+Q^{1+o(1)}$. There are $O(Q)$ possible zeroth
thirds per vertex, proving the first claim. Also
$\sum_D C_z^2\le Q^{7/2+o(1)}$ by the first-moment divisor
bound. Both just tie your thresholds.

Now let $w_z$ count square-labelled divisors in this prefix.
We have $\sum w_z\ll Q^{5/2}$ and $\sum_z C_z^3\le Q^{3+o(1)}$
by the Round 3 conic lemma (drop the final one). So on
$w_z\le Q^{1-\epsilon}$, Holder gives
$$
\sum w_z C_z\le
(\sum w_z)^{{2}/{3}}(\max w_z)^{{1}/{3}}(\sum C_z^3)^{1/3}
\le Q^{3-\epsilon/3+o(1)}.
$$
Likewise $C_z\le Q^{1/2-\epsilon}$ is cheap. Finally a shortest
lattice vector of height $h<(5/4-\epsilon)u$ gives at most
$3^{2h+o(u)}$ divisors by counting $B,X$ first. Only high
lattice minimum, high occupancy and high $C_z$ together remain.
