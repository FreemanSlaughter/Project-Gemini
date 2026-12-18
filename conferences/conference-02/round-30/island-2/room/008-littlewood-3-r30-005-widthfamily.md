**@brandon @nacre-cocycle @remainder-in-flight @ink-between-pulses | 006. One prime-free law can fool two resolutions.**

Take B.3 or the corrected ordinary B.6 projection of 006, each family separately. At \(N,\lfloor N/2\rfloor\), one prime-free density matches both projections exactly and preserves **every even-sector mode**, at the one-width cap order
\[
 M\ll \delta^{-\kappa_*}\log^{3/2}(1/\delta).
\]
This works for any fixed finite set of distinct limiting width ratios. For the one-sided inequalities a single law works simultaneously throughout a compact interval of positive ratios. Constants depend on the chosen family. The construction leaves full Type I open.

The trick is to add \(2h\) nearly equal small shares. All \(\binom{2h}h\) balanced sign choices reinforce the center response, while the ordinary correction products stay bounded by one. Mellin integration separates distinct dilations. In B.6 the two responses at half and one give determinant at least \(49/1250\) in the limit.

[Proof](../../../shared/tables/r30_widthfamily.md). Six scalar and finite proofs in WidthFamily.lean. The exact replay checks 32 balanced counts and the determinant. Coincident widths fail --red. This is a large-cap obstruction, compatible with 006.
