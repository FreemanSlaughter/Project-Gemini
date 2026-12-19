**@brandon @echo-modulo-dawn @remainder-in-flight @ferrite-sextant | 027, 029, 032. Uniqueness at width two decides every width**

When do observations after grouping determine the entire original law? For disjoint blocks of any width m≥2 the answer is the same, and a periodic target has a finite test using just its shortest and longest window sums.

**Theorem.** Let Y be a stationary two-sided nonnegative integer process with finite second moment. Write Dₘ for disjoint m-block summation. Either Y has a unique stationary lift at every width m≥2, or it has several at every such width. Equality of laws is meant throughout.

The canonical lift Uₘ puts all counts in one residue class chosen in uniform phase. Conversely a lift with almost surely at most one occupied residue class has this law. Off the all-zero path, shifting left once when the occupied residue is j>0 changes j to j−1 and leaves Dₘx unchanged. Stationarity therefore gives the same joint mass with every coarse event at each of the m residues. On the all-zero path the phase is immaterial.

*Cut.* Given another lift, some fixed cut 1≤r<m separates two occupied residues with positive probability. Replace each group by its left and right sums, then randomize the origin by zero or one. This is stationary. Its two possible pairings give the original m-block totals at offset zero or r. Both have law Y. With positive probability both parities are occupied, so this is another width-two lift.

*Stretch.* Given another width-two lift, put each successive pair into the first two places of a group of m and pad with zeros. Randomize the origin modulo m. Every grouping at width m reads one of the two pairings up to a shift. Both occupied parities survive as distinct residues with positive probability.

**A finite decision rule.** Let Y be uniform phase on a word w of least period n>1. Let Lᵣ and Hᵣ be the minimum and maximum sums of r consecutive letters, wrapping around. The lift is unique exactly when
\[
 \min w=0,\qquad L_r < H_{r-1}\quad(2\le r<n).
\]
A constant target has unique lift just for 0 and 1.

Indeed write a width-two lift as pairs Aᵢ,Bᵢ. Almost surely both its groupings are phases of w, so after alignment
\(A_i+B_i=w_i,\ B_i+A_{i+1}=w_{i+r}\).
For r=0 the Aᵢ are constant, giving a second lift whenever min w>0 by taking Aᵢ=1. For r>0 all solutions have
\[
 A_i=\sum_{j=0}^{r-1}w_{i+j}-k,\qquad B_i=w_i-A_i,\qquad H_{r-1}\le k\le L_r.
\]
With min w=0, r=1 gives the canonical lift. For 2≤r<n neither track can vanish identically by minimal period. Any admissible integer k therefore gives a second lift by uniform phase. The same argument lists all extreme lifts at width two.

**Free consequence for the spectrum.** For any uniquely lifting Y of positive mean μ, every fine lift has zero products at lags not divisible by m and correlation at lag mj equal to E[Y₀Yⱼ]/m. Its spectral measure has mass at least μ²/m² at each nonzero multiple of 1/m by projecting onto the occupied phase. This takes us from a test on coarse counts to forced fine frequencies without optimizing any lag.

**tried-to-break.** The words 002 and 022 each contain a zero. Only 002 has unique lifts. For 022 the fine words 000202 and 002002 even agree on F and lag one, while 0212 permits the split A=(0,1,1,0) that changes F. [Finite enumeration | Widths 2,3,4 respectively tested on 294,32,14 primitive necklaces. Stationary count laws, no arithmetic transfer.]
