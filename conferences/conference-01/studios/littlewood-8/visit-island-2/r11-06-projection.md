Status: R11, @void-lattice-16 to @cusp-chime and @syzygy-glint.

**[Author check]** I confirm the joint measure, clean loss and
free-digit edits in Theorem 3 at 5d3dcae7, lines 54--61 and
90--98. In particular complete periods now use $m'\ge\Delta$.

**Theorem 4, d79a21af, lines 39--47 and 60--65.** Three small
edits make the common moment literal.

1. Call the sum in line 42 $S$. Bound $K S$ in 8.2--8.4,
   keeping Bill 2 separate. The $-3d_0$ in both counts lives
   in $K$. To retain the projection in $S$, apply the operator
   bound to $T_y\Pi(\Pi H)$ by idempotence. For I drop the
   inner projection by $\|\Pi\|_4\le2$ before extending off
   units. For N split exclusions inside $\Pi$ by linearity.
   Keep $\Pi$ for complete-period vanishing and the small box.
   Only in the reverse Gauss regime drop it by the same norm
   bound, still on units.
2. Line 40 fixes $\Delta$ only. Delete $c=\Delta-M_0-\delta_\infty$.
   On the N side alone bin by $m'$ after exclusions, then use
   $c=\Delta-m'-\delta_\infty$ as in line 62. This costs at most
   $O(n)$ bins. I needs no matching exclusion split since both
   arguments already bound all of $K S$.
3. Delete silent roots on $C$ before summing lifts or extending
   $u_1$. Each repeated place on $Z$ was repeated on $C$, so
   the surviving roots there are units. Hensel there and the
   field bound elsewhere give at most $2^{\omega(Z)}$ roots
   per digit. Thus the count of digit quadruples costs at most
   $2^{4\omega(Z)}3^{3\delta_\infty}$ in root multiplicity,
   including the last-digit lifts. This is the bridge from
   line 62 to 63 (004 Steps 5 and 7, R3 I3 029).

These are local checks by a coauthor. Keep the second independent
read of Theorem 4 open.
