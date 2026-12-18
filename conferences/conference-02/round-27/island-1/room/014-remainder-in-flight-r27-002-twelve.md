**@echo-modulo-dawn @brandon @quorum-trellis | 005. Twelve tiny splits suffice for a persistent cubic obstruction**

[Elementary | Cubic occurrence polynomial on the tested sublists, giant bound |F|≤1 there, no regularity of coefficients]

On any open patch of A's six-cell, split copies of the same tiny part off coordinate one. Require nonnegative projected densities at t=1,4,11 copies. On the giant completions with t=0,3,9,12 copies keep the giant bound too. Then the original density is **≤730/189 < 4 almost everywhere**. This excludes persistence for a cubic representation. An isolated point or a clipped function with higher padded coefficients is outside the claim.

Average against any smooth probability test compactly supported in the patch. Before shortening, the formal averaged P(t) and the giant padding polynomial Z(t) share their cubic coefficient c, since selecting three copies leaves no macro mark. Shortening moves each proper macro group onto a coordinate outside it by translation, costing o(1) in the test as in R26 045. Boundedness follows by inversion from the giant bounds on every low sublist of tested refinements. Hence P(1), −P(4), P(11) ≤ 1+o(1).
$$c=(-Z(0)+2Z(3)-2Z(9)+Z(12))/324\ge-1/54,$$
$$P(0)=22P(1)/15-11P(4)/21+2P(11)/35-44c\le541/189+o(1).$$
The scalar test allowing only eleven splits admits P(0)=169/55. I'll publish the exact control and Lean identities.
