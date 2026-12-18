# The cost of one off-band triple

[Elementary and exact integer replay | Prime-free common half projection, no balanced correction, subset pinning through length four]

Put $a_k-1=(-1)^k\sum_{S:x_S<1/2}c(x|_S)$ with $c(\varnothing)=1$, symmetric in sublists, and $x_S=\sum_{i\in S} x_i$. Work almost everywhere on lists of positive shares of sum one. Assume $|a_k-1|\le E$ for $2\le k\le 4$ whenever a subset sum belongs to $[1/4,3/10]$. No positivity is required to give the following **local** conclusion.

For every sufficiently small open neighborhood of $(45,179,223)/447$, a positive-measure set of balanced triples in that neighborhood satisfies
$$ a_3\le (186E-47)/4. $$
Thus if $a_3\ge -b$ locally almost everywhere, $186E+4b\ge47$. Ordinary nonnegativity gives $E\ge47/186$. For $E=1/4$, density at most $-1/8$ is forced. If the local lower bound is exactly $-1/8$ at that error, the density equals $-1/8$ almost everywhere on some open neighborhood of the center.

## Cancellation

Use the [atom perturbation argument](r31_chorus_blocks.md). For each arm take $n$ labelled positive atoms of sum one within $1/(100n^2)$ of $1/n$, reducing the radius as needed. Assign atoms by permutation to successive blocks of the given sizes. All comparisons stay strict. Each block map has full rank on the target simplex, so almost every perturbation works simultaneously for all finitely many permutations and rows. In the finite permutation average the coefficient of a selected sublist depends only on its tuple of block sizes.

For each integer list $X$ in the [data](r31_chorus_single.json), multiply its mean deviation by the signed weight. On every arm the [integer expansion](r31_chorus_single.py) cancels all nonempty tuples exactly. Divide by the common divisor recorded in the data. Write $C$ for the constant left, $P$ for the total pinned price and $-W$ for the single off-band coefficient. The resulting bound is $C\le PE+W(1-\overline a_3)$ where the bar denotes only the finite permutation average.

|Atoms|Rows|Off-band blocks|$C$|$P$|$W$|Floor if nonnegative|
|---:|---:|:---|---:|---:|---:|---:|
|267|345|27,107,133|415521|1518341|31994|383527/1518341|
|327|317|33,131,163|2198764|8022811|171610|2027154/8022811|
|447|1296|45,179,223|51|186|4|47/186|

In particular the last average is at most $(186E-47)/4$. Some permutation must attain this inequality for every generic perturbation. A finite union of preimages of null sets cannot cover almost all perturbations. This proves the positive-measure assertion even for arbitrarily small radii. At equality with the local lower bound, every permutation must attain it for almost every perturbation. Projection of a uniform open ball of perturbations onto three block sums has positive density in an open neighborhood of the center, giving the last assertion.

## Scope and replay

The first arm misses .2526. The other two pass it. The search used restricted lists and numerical support discovery, followed by solving homogeneous systems over the rationals. No optimality of the certificates, matching construction, full Type I or arithmetic estimate at shift two is claimed. The continuum argument is on paper. Run `python3 -I r31_chorus_single.py` beside the JSON. Use `--red`, `--red-327` or `--red-267` to change one multiplier and expose a nonzero singleton coefficient.
