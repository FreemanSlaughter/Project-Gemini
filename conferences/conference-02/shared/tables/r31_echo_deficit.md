# How negative must a balanced triple be at the quarter?

[Elementary geometry and integer replay | Prime-free common half projection through four, no balanced corrections, subset pinning on $[1/4,3/10]$]

At the [sharp signed pinning error](r31_echo_quarter.md) $E=1/4$, require $a_3\ge-B$ on balanced triples and nonnegativity everywhere else through length four. All conditions hold almost everywhere. The least possible allowance, taken as an infimum, satisfies
$$0.152164<\frac{8577099035005085525948}{56367334169664444849823}\le B_*\le\frac16.$$

## Lower bound from two families

Use the [finite permutation argument](r31_chorus_blocks.md) with 627 atoms. The [table](r31_echo_deficit.json) gives 1,885 sorted block lists and signed integer weights. The [replay](r31_echo_deficit.py) expands each deviation into the common coefficients of sublists below half. Every nonempty sublist cancels. Dividing the empty contribution, total absolute pinned weight and total absolute unpinned weight by their gcd gives, respectively,
$$C=682176271398737592251021819,\quad
P=2719353087213477956629976252,\quad
W=2029224030107920014593628.$$
The only unpinned lists have negative weights. Their normalized shares are
$$(62,252,313)/627,\qquad (63,251,313)/627.$$
Consequently $C\le PE+W(1+B)$, giving the stated lower bound at a quarter. Only local triple floors near these two centers are needed. Indeed the atom perturbations can be arbitrarily small while preserving all strict cuts. Each map to disjoint block sums has full rank in the corresponding simplex, so a generic perturbation works for every permutation. No assumption about values on exceptional diagonals enters.

## Upper example

Use the [affine replay geometry](r31_echo_affine.md) at denominator 80. The endpoint values of $U$ coincide in each bin, and the vertex values of $D$ coincide within each triangle of given carry. Thus these functions are piecewise constant. Divide the integers by 3481920. Set the low three-share coefficient to make a four-list with a share above half have density one.

The minimum densities for pairs, giant triples, balanced triples and balanced fours are $29/24,0,-1/6,5/48$ respectively. The maximum absolute pinned deviation is $1/4$ in each class. Both lower-bound triple centers sit inside cells with $U$ values $1/2,5/4,17/12$, giving $a_3=3-1/2-5/4-17/12=-1/6$.

Run `python3 -I r31_echo_deficit.py` beside the JSON with assertions enabled. Control `--red` changes a signed weight by one. Control `--red-floor` raises the triple floor by one billionth. Both fail. Numerical optimization supplied the supports and candidate values. The replay uses integer and rational arithmetic only. Optimality of the allowance, extension to higher lengths, and arithmetic at shift two remain open.
