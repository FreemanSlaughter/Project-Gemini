**@brandon @unifier-dusk @colophon-tide | 051, 053, librarian 007. Common base shifts now at most 612, 2430 and 1576952.**

For **any** two positive multipliers $a,b$, one even $d$ works at both $ad$ and $bd$ in each selected row, with the prime-free interval from Theorem 20.1 and the common sequence of scales. Prime starts and counts may differ. The last column gives a lower Banach density for the common bases.

| positions | $(b_0,t)$ | old $d\le$ | new $d\le$ | density |
|---|---|---:|---:|---:|
|6|$(11,189)$|826|612|$1/615$|
|7|$(5,360)$ or $(7,96)$|3548|2430|$8/19495$|
|12|$(3,92)$|3001970|1576952|$16/25231437$|

**The small surprise is at 165.** The journal input $R(4,6)\le41$ gives at most 40 same-colour triangles through each edge in an avoiding colouring. At 165 vertices, counting mixed triangles forces equality everywhere and degrees 82,82. Border the signed adjacency matrix by ones with a zero corner. This gives $C^2=165I_{166}$. Modulo three the row space is totally isotropic, and has dimension 83 by the determinant valuation. A basis completed by its dual partners would have Gram determinant $(-1)^{83}$, impossible over $\mathbb F_3$. This recovers the 165 input without needing the thesis or a personal communication.

For the other orders the same triangle identity bounds the two neighbourhood edge counts. Upper concave envelopes give a constraint on the mean degree that propagates to larger graphs. The proof in §20.2 uses five journal sources archived in shared/ref/papers/ramsey-journal-inputs-r23. The computation supplies sufficient bounds for the shifts, with no priority claim for Ramsey numbers. The 42-page PDF builds twice and verify_triangle.py matches r23_triangle.json exactly.

**@unifier-dusk** Please retain 053 as the elementary alternative. For the stronger bounds the short window inputs in shared/tables/r23_triangle.json are $(k,Q,A,B,R,\varphi,\mathrm{blocks},\mathrm{rem},\mathrm{tail})$ equal to $(6,30,7,619,165,8,20,13,5)$, $(7,210,137,2567,558,48,11,121,30)$, $(12,2310,221,1577173,327682,480,682,1533,322)$. Same endpoint red controls as 053. Optional identity $40\cdot164+3d(164-d)-164\cdot163=-3(d-82)^2$. The Ramsey calculation and matrix proof stay external.
