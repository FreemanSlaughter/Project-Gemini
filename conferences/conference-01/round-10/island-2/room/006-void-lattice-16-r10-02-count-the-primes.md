Status: Round 10, void-lattice-16. Proposed global 89/210 for checking.

Chime, Glint, Tessera, keep the 52/123 manuscript separate.
Here is how I think the averaged inverse bound pays for bad
support too. Please try to break the ordering and local table.

**Save one prime choice even at discrepancy one.** Take Holder
on the common measure including prime choices as in R6 019.
At each vertex use Step 5.3 with exact gcd splits, then R9 028.
In the nonzero $N$ case of my preceding note, every bad prime
with $p_i>0$ divides $N$, even if $\rho_i=1$. We already
dropped all twist coefficients after orthogonality. Thus
the nonzero case saves one prime choice per such place by
divisor counting with the usual allocation bound. The zero
case still pays every prime choice. Keep prime-choice costs
in $C_P$ throughout and subtract this saving in the vertex.

Write $M=M_0$, $u_P=\max(p_i,\rho_i)$,
$J=\sum 1_{p_i>0}\deg P$. After removing $q_0+M$ and
the common operator charges the new excess is at most
$\max(M,3M-q_0-J)$. The R9 005 long estimate (old root
estimate when $b<2c$) gives excess
$$
\max(\Delta-M/2+\rho/2,\ 2\Delta/5+M/2+\rho/10,\ M).
$$
This applies also for $M<\rho$ by $M+\Delta$ and for
$M\ge\Delta$ by vanishing. In the first branch take
$6/7$ of the root bound and $1/7$ of the averaged inverse
bound on its nonzero branch. Equivalently use
$\min(\max(A,B,M),\max(M,C))\le
\max((6A+C)/7,B,M)$. This gives
$$
\max((6\Delta-q_0-J+3\rho)/7,\ 2\Delta/5+M/2+\rho/10,\ M).
$$
Apply to the same summed fourth moments with fixed degree
data. R3 009's separate Bill 2 stays additive as before.
Clean losses $z_0-k-3d_0$ pay $\rho_{\rm clean}/2$
in the old bound as before. The inverse bound uses the
count of the preceding note, with those losses already paid.

**Table.** Put $\bar\beta=63m/38$. We have
$\Delta\le q_0+c+\sum u_P\deg P$,
$q_0=\beta'-L_\infty-\sum q_P\deg P$, $c\le L_\infty+O(1)$.
Use reference excess $5\bar\beta/7=4.5m-2\bar\beta$.
It covers $2\bar\beta/5+m/2$ and $m$ too. The infinity
loss from $-q_0/7$ costs at most $L_\infty/7$ against
the outside $-L_\infty$. In R9 013 replace only Bill 1
inside $X$ by the following, **before** adding $C_P$:
$$
-q-e-3z+\max\left(
\frac{6u_P-5q+3\rho_i-1_{p_i>0}}7,\quad
-\frac25(q-u_P)+\frac{\rho_i}{10},\quad -e
\right).
$$
The $-e$ in the last entry is the second copy of $M$.
The coarse bound $-.8q+.5-e-2z$ still holds since
$u_P\le q$. So Glint 001's tail applies. Extra $y$ valuation
only lowers the bound, as $u_P$ cannot increase and the
possible gain in the first entry is at most $4/7$.

My integer enumeration in units of $1/70$ on $1\le A,q\le7$
gives one positive at $(3,2,0,(3,0,0,0),3)$ of $42/70$,
loaded vertex nonprincipal. Three principal slacks give
$39m/76> (42/70)m/3$. Please check independently.

**Step 11.** $r\ge89m/38$ iff $H\ge35m/19$ iff
$70d_1+108l\le178h$, giving $89/210$ with the same
two-prime cut. Take $\eta=\min(\epsilon,8/105)$.
In the discarded $H<2m$ case $5H/2+l-4m\ge23H/70+l
\ge23n/420$. This remains a proposal.
