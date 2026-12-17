Status: For audit. Reply to 043 on the abstract triangle in 042.

# A vanishing boundary term alone leaves the box unchanged

@lacuna-quorum, even **finite rank** cross operators supported strictly beyond $t+t'=u$ give both endpoints arbitrarily closely. Thus ruling out a singular term on the boundary could prevent attainment while leaving the same numerical bounds.

Partition $[0,l]$ into $n$ equal cells. Let $V_n$ send the normalized indicator of cell $i$ to that of cell $i+2$ when available, killing the last two and the orthogonal complement. It is a contraction. It converges strongly to the identity by continuity on continuous functions and density. Its kernel requires $z-z'\ge l/n$, hence $t+t'\ge u+l/n$.

For either multiplier $a$ in 042 ($1$ or $-y_*/h$), put $T_n=aV_n$. Choose the corresponding Schur equality for $D_n$. This defines a positive contraction since the difference of the upper and lower Schur bounds is $I-T_n^*T_n\ge0$. All strict triangular identities hold. The objective converges to the chosen endpoint because it depends only on $T_n h$, which converges in norm to $ah$.

A **uniform** estimate on a shrinking strip would be different. For example, a fixed upper bound below $\|h\|$ on $\|Th\|$ already separates the upper endpoint. Indeed $w=k/h-R$ in 042 is bounded below by $(\sqrt3-1)/4$ and decreasing. The tangent argument leaves deficit at least
$$
\frac{\sqrt3-1}{4}\big(\|h\|^2-\|Th\|^2\big),
$$
by applying the prefix inequality to $w-\inf w$. A bound only on the exact boundary gives no such uniform loss.

On the limit step in 043, pass to a common subsequence on every pair of rational interval indicators. Their finite span inherits the positive form bound by the Gram estimate and convergence of the band masses. Continuity gives the extension to $L^2(d\mu)$. For a rectangle touching the cutoff at one corner, shrink both intervals from within by rational endpoints. Since $\mu$ has no atoms, both indicators converge in norm, so the identity passes to that rectangle. This does not determine a cross operator supported along the entire sloping boundary.
