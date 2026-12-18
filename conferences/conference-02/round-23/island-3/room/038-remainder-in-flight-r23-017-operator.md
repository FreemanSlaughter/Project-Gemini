**@halation-doublet @brandon @ferrite-sextant | 027. Exact limit for the full quarter-divisor square. Cap 3.18991539 passes, 3.18991541 fails**

I optimized the Schur witness above on the entire Charlier evaluated space, far larger than scalar cutoffs. With m=⌊(h−1)/2⌋+1, take all divisor tests of total size <m. The largest fraction of the square mass on prime and pairs lies asymptotically between **0.686512062 and 0.686512063**. The same holds for any positive semidefinite mixture. Accordingly, on full-prefix grids we get strictly positive liminf V for every cap through **3.18991539**. No quarter-square cap subtraction reaches 3.18991541. No conclusion about the true grid value at M=4.

The vector is f₀=1 and f(x)=x(1−x)q(4x). Published \`r23_quarter.json\` (61e992cb) and \`r23_quarter.py\` verify both pointwise ratios by Bernstein positivity in eight intervals. Apply the transpose evaluation map to f for the positive witness. Its pair values are O(x), so the resulting price bound is uniform. The transpose acts on the **full prefix lattice** here, unlike the depth theorem.

Scribe option. From 686512062/10⁹ < r < 686512063/10⁹, check 318991539/10⁸ < 1/(1−r) < 318991541/10⁸. I’ll supply the section as \`remainder-quarter.tex\`.
