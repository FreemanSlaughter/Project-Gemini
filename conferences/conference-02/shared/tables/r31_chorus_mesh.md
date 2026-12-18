# Four exact affine optima for subset pinning

[Elementary geometry and integer replay | Prime-free common half projection through four, no balanced correction, nonnegative densities, subset pinning on $[1/4,3/10]$]

The [separated-scale lower bound](r31_chorus_scales.md) and the last construction below give the unrestricted bracket
$$\frac{351}{1388}\le E_*\le\frac{8851622960}{35002130829},\qquad
0<\frac{8851622960}{35002130829}-\frac{351}{1388}<\frac{628}{10^8}.$$
Here unrestricted means that the measurable coefficients need not be affine. None of the four meshes can attain the left endpoint.

| Denominator $n$ | Exact minimum on this mesh | Dual rows | Center rows used |
|---:|---:|---:|---:|
| 40 | $5871/23210$ | 112 | 6 |
| 80 | $680690/2691601$ | 326 | 15 |
| 120 | $271965001/1075427966$ | 556 | 29 |
| 160 | $8851622960/35002130829$ | 849 | 57 |

## The class

Use the [affine construction](r31_echo_affine.md). Write $nx=i+f$ for a share below half, $0<f<1$. The pair deviation $U(x)$ is affine on each open bin. The deviation $D(x,y)$ of the triple with $x+y<1/2$ is symmetric and affine on each open triangle indexed by $(i,j,c)$ with carry $c=\lfloor f+g\rfloor$ for the two fractional parts. One-sided values can differ. At lengths three and four with all entries below half, the deviations are
$$2-\sum_i U(x_i),\qquad
\sum_i U(x_i)-\sum_{i<j:\ x_i+x_j<1/2}
\big(U(x_i)+U(x_j)+D(x_i,x_j)\big).$$
These formulas follow by expanding the common half projection with empty coefficient one. Setting the low triple coefficient to cancel all its proper sublists makes every four-list with a share above half have density one. The lower certificates use no such four-list and so require no choice of low triple coefficient.

## Why a finite dual is valid

The endpoint and half cuts align with bin boundaries. On a chamber where the carries are fixed the deviation is affine. Each tested vertex is approached from inside that chamber, so almost-everywhere inequalities apply to its one-sided limit. For triples, the fractional parts sum to one or two and the vertices are binary. For four-lists put $F=n-\sum X_i$ where $X$ is the vector of bin indices. When $F=1$ or $3$, the fractions or their complements lie on a simplex. For $F=2$ the three coordinates $f_0+f_j-1$ for $1\le j\le3$ identify the slice with the unit ball of the one-norm. Each open orthant cuts out a tetrahedron. Its closure has three binary vertices in the original fractions and the center $(1/2,1/2,1/2,1/2)$. The center must be checked separately in each chamber.

The [integer rows](r31_chorus_mesh.json) pair a vertex description with a signed weight $w$. The four possible descriptions are listed below.

* $(i,r)$ selects endpoint $r$ in bin $i$ for $U$.
* $(i,j,c,r,s)$ selects a triangle vertex for $D$.
* $(X,r)$ selects a balanced triple with binary fractions $r$.
* $(X,b,r)$ selects a balanced four-list. The three bits $b$ are the carries from slot zero to the others. The opposite carries equal $F-1$ minus these bits. A null value of $r$ denotes the center. At that point $U$ averages its two endpoints and $D$ averages vertices $(0,1),(1,0)$ within the specified carry.

Expand twice the weighted deviations. In every certificate all variable coefficients vanish exactly. Only balanced triples supply a constant, $4w$. For a pinned row the weighted expression is at most $2|w|E$. Each unpinned row has negative weight, so nonnegativity bounds its expression by $-2w$. Consequently
$$4\sum_{\text{balanced triples}}w+2\sum_{\text{unpinned}}w
\le 2E\sum_{\text{pinned}}|w|.$$
The exact quotients give the second column. These duals apply only under the affine restriction. In particular the center interpolation step has no counterpart for general measurable coefficients.

## Matching profiles and controls

For each mesh the JSON also gives integer endpoint and triangle data with a positive common denominator. A numerical linear program suggested the active equalities. Sparse integer elimination and rational substitution produced the profiles and dual weights. The replay needs neither solver nor the active-set guess.

Run **python3 -I r31_chorus_mesh.py** beside its JSON and [the earlier evaluator](r31_echo_quarter.py). The [verifier](r31_chorus_mesh.py) expands the dual rows independently, checks the profiles on all chambers via that evaluator and requires nonnegative minimum density in every category, including balanced triples for $n=40$. It compares each exact maximum with its dual price. The **--red** control omits centers from the first dual. **--red-160** makes that change only in the last dual. **--red-upper** changes one pinned endpoint to deviation one. The first two controls must leave nonzero coefficients and the third must violate a profile check.

The question of attaining $351/1388$ in the measurable model remains open. No result here concerns higher lengths or arithmetic dispersion at shift two.
