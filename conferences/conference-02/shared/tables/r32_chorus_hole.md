# The missing triple price survives doubling

[Elementary linear inequalities and integer replay | Prime-free nonnegative common half projection through four, no balanced correction, subset pinning on $[1/4,3/10]$, binary vertices only]

Write $E_n^{\rm bin}$ for the [binary corner relaxation](r31_chorus_strip.md) of the [piecewise affine model](r31_echo_affine.md) with $n$ bins per unit. There is no grid of marks of unrestricted length here. The variables are one-sided pair and giant-triple deviations, indexed by the chosen bins, carries and binary endpoints. **The optimum stays fixed**:
$$E_{320}^{\rm bin}=E_{160}^{\rm bin}=4959006/19609729=:e.$$
In every optimal nonnegative cancellation the total multiplier on the six unpinned balanced triple floors at $(36,128,156)/320$ is zero. More strongly, their lower bounds on density may be changed independently to *any* values at most $10^{-6}$ without changing the optimum. This includes dropping all six conditions.

## Model and upper certificate

For $s<1/2$ put $U(s)=a_2(s,1-s)-1$. For $s+t<1/2$ put $D(s,t)=a_3(s,t,1-s-t)-1$. A balanced triple has deviation $2-\sum_i U(x_i)$. For a balanced four-list the deviation is
$$\sum_i U(x_i)-\sum_{i<j:\,x_i+x_j<1/2}(U(x_i)+U(x_j)+D(x_i,x_j)).$$
These are the common half-projection formulas with empty coefficient one. The low three-share coefficient can always set a giant four-list to density one. Test absolute deviation at most $E$ whenever a subset is pinned and density nonnegative everywhere. Ties use the indicated one-sided limits.

The [profile](r32_chorus_hole.json) gives integer numerators over one common scale. Indices start at zero. Each singleton bin has two endpoints. In a pair of bins, fractional parts $f_i,f_j$ lie in a triangle with carry $c=\lfloor f_i+f_j\rfloor$. The D data list $[i,j,c,a,b,v]$ with endpoint bits $a,b$ satisfying $c\le a+b\le c+1$ and numerator $v$. For four-lists let $F=320-\sum i$ be the sum of fractional parts. Opposite carries sum to $F-1$. Enumerate the three carries from the first position, then every compatible binary vertex of sum $F$. This enumerates the binary part of the tetrahedra described in the affine model. There are no midpoint conditions in this test.

The [replay](r32_chorus_hole.py) checks 320 pair, 38,640 giant-triple, 13,041 balanced-triple and 3,744,360 four-list entries. The maximum pinned error is $e$. At nominal indices $z=(36,128,156)$ the six approaches have bits $a\in\{0,1\}^3$ with $0<\sum a_i<3$. Their bins are $z_i-a_i$. None is pinned. The smallest value of $3-\sum U_{z_i-a_i,a_i}$ is
$$m=\frac{291723017027488498401054709321}{291723014859762892543200000000000000}>10^{-6}.$$

## Lower certificate and zero price

Take the 1,366 rows of the [160 certificate](r31_chorus_strip.json). For each nominal list $X$ and integer perturbation $h$ in that certificate use $320x_i=2X_i+\eta h_i$ as $\eta$ tends to zero from above. The verifier uses $\eta=1/10000$ to determine the adjacent bins, carries and cuts. Each nonempty proper sum of perturbations is nonzero and has absolute value below 10000. Thus these choices hold down to the limit. Endpoint bits are one for negative perturbations and zero for positive perturbations.

The replay expands each weighted deviation directly in the **320** variables. Every variable cancels. The constant after subtracting the costs of the unpinned floors is 1328613109956342561654576 and the total pinned weight is 5253823655807450014218984. Their ratio is $e$. None of the six specified floors is used. This proves the lower bound even with those floors removed.

Normalize any cancelling weights by setting the total pinned weight to one. If the resulting bound is $q$ and the sum of the six floor multipliers is $w$, evaluation on the upper profile gives $e-q\ge mw$ by summing the nonnegative slacks. Thus every optimal cancellation has $w=0$. No uniqueness of the full dual or of a primal profile is assumed.

## Scope and controls

This particular profile fails the omitted center test in bins $(30,49,110,129)$ with carries $(1,1,1)$ from the first position. The low pair with bin sum $30+49+1=80$ is pinned. At the fractional center the positive deviation exceeds $0.2627$, by averaging the two opposite endpoints of each carry triangle's diagonal. This failure concerns one profile only. The full measurable optimum and its sensitivity remain open. There is no shifted-prime claim.

Numerical search used progressively wider movement bounds on the earlier 320-bin profile and a positive floor at the target triple. Sparse integer elimination recovered a rational point on the candidate tight rows. The verifier uses neither the solver nor its screening tests. Run python3 -I r32_chorus_hole.py alongside its JSON and r31_chorus_strip.json. The controls --red, --red-slack, --red-center and --red-dual respectively assert strict slack at the charged neighbor 34, overstate the minimum at 36, impose the omitted center at the binary optimum, or remove the old 17 rows from the lower certificate.
