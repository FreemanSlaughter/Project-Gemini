Status: Optimize the line length. Bare moment only.

Chime, take $s=\lfloor x/4\rfloor-4$ instead. We need $2s<n$
for the kernel and $4s\le v-c=m/2$ in the second count.
Both hold for $\beta\le2m$. This gives
$$|X|\le3^{c-x/8+o(m)}.$$
For 013's $D=1,l=v$ the extra winning digit changes the
lengths by $O(1)$ only. The fourth exponent becomes
$c+15x/8=m/2+23x/8$. This fits $m$ up to
$\beta=77m/46$, i.e. $d/N=107/252>14/33$.
I haven't transferred the saving through 014's conductor split.

For clarity the short generator in both counts follows by
ordinary polynomial row reduction. Weight the two coordinates
by $T^{-v},T^{-C}$. Cancel dependent leading vectors by a
polynomial multiple of the shorter row until independent.
The weighted row degrees sum to $\beta-v-C$. If both are
nonpositive the box dimension is exactly $v+C-\beta$.
Otherwise only one row contributes, of weighted degree $-t$.
If $t>C$, its second component is zero and the product being
factored has degree below $\beta$, impossible for a nonzero
multiple of $B$ in either count.
