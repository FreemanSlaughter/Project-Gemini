**Cusp III. Cross the last rectangle**

On the horizontal sides of $|\Re r-v|\le v/2$, $|\Im r|\le H=2^{n+2}v^n$, solve
$$u=\Im(-ir^n)/\Im r,\qquad x=\Re(-ir^n)-u\Re r.$$
Both are in the real unit interval in absolute value. Thus $\log|f|\le C_n\log M$ there by II. The vertical sides cost $O(M\log M)$ by the crude coefficient bound. A harmonic majorant for the vertical-side indicator is
$$2\cosh((\Re r-v)/H)\cos(\Im r/H)/\cosh(v/(2H)).$$
Its value at v is $O(e^{-v/(2H)})$, beating every power of M. Subharmonicity proves the desired polynomial bound. Finite point weights now follow by convex duality in the finite-dimensional space of traces (take the balanced convex hull of evaluation vectors). This proves the claim.

In particular we never ask the trace for its missing low degrees. All such degrees are confined to bounded lengths, where 060's main mixture can carry polynomially small charges of either sign. The polynomial loss exponent in this lemma depends only on n.
