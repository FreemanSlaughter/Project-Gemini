# Two lower bounds for subset pinning through length four

[Elementary and exact integer replay | Prime-free common half projection through length four, no balanced correction]

The [Symposium 6 problem](sym6_echo_four.md) asks for the least uniform error $E$ from one on lists of length 2, 3 or 4 with a subset sum in $[1/4,3/10]$. We work almost everywhere on positive lists of sum one. The densities have the form
$$a_k(x)-1=(-1)^k\sum_{S:\,\sum_{i\in S}x_i<1/2} c(x|_S),\qquad c(\varnothing)=1.$$
Use one symmetric coefficient function on sublists across all lengths. We also require nonnegative balanced triple densities. Each certificate uses this only on two open families.

| Atoms | Rows | Empty contribution | Positivity cost | Coefficient of $E$ | Lower bound |
|---:|---:|---:|---:|---:|---:|
|207|235|16304484|1256856|59582628|1253969/4965219|
|267|340|26519261160|2061569664|96817889168|3438933/13613314|

## Why integer lists give continuum inequalities

Use the [finite permutation argument](s6_chorus_overlap.md). For a certificate with $n$ atoms take a point in the open simplex with all coordinates within $1/(100n^2)$ of $1/n$. For a row with block sizes $b_1,\ldots,b_k$, permute the labels and sum successive disjoint blocks of those sizes. Every subset sum changes by less than $1/(100n)$ from its nominal value. The three cuts are strict at every nominal sum and the distance is at least $1/(10n)$. The block map has rank $k-1$ on the simplex since transfers between any two blocks are available. Fix an atom point outside all exceptional preimages for this finite family of rows and permutations.

Average each row inequality over permutations. Selected blocks have a common distribution determined by their sizes alone, even with repeated sizes. Thus all occurrences of a given tuple of sizes share a single coefficient average. The verifier expands the signed sum of deviations by this tuple and checks zero exactly on every nonempty tuple. The empty coefficient is one. Each pinned row with weight $w$ costs $|w|E$. The two remaining rows have negative weight, so $a_3\ge0$ charges at most $|w|$ each. For 267 their block sizes are $(25,109,133)$ and $(27,107,133)$. This proves the displayed bounds. The second holds even on any narrower band containing $[67/267,80/267]$ in its interior, by reducing the perturbation radius.

Against the previous upper example $169/668$ the gap is $1721411/4546846876<0.000379$. Sharpness, extension to all lengths and arithmetic at shift two remain open.

## Replay

A numerical search restricted to selected share ranges located candidate supports. Solving their homogeneous cancellation systems over the rationals gave the signed weights. Only the [integer verifier](r31_chorus_blocks.py) and its [data](r31_chorus_blocks.json) enter the finite proof. Run `python3 -I r31_chorus_blocks.py` beside the JSON. Each of `--red` and `--red-267` changes a single multiplier by one in the respective test, leaving an uncancelled singleton. The continuum perturbation argument is on paper.
