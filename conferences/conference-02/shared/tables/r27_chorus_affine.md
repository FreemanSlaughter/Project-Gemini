# An affine test on the negative part of C126

[Elementary finite duality + the R26 ordinary cell enclosures | Conditional necessary alternative, no bound on the true prime shift]

In the notation of r26_defect.md use the prime-free, nonnegative half-census setting and ordinary prime units. For $C_{126}\ge-.86-o(1)$ the necessary excess is
$$\nu[W(a-2)]\ge .000737206463-o(1),\qquad W=1_{\rm free}(-K)_+.$$
Here a free list has normalized parts between 1/15 and 7/15 and no subset total in [7/15,8/15]. The R26 support and mass inputs used below are that W lives on 6, 8 and 10 parts, of ordinary W-masses at most $(188103549,1414,1)10^{-12}$ respectively. These are from r26_chorus_reference.json (six_signs_lo) and cb25_centroid.json (tail). The mass and excess inputs are imported, not proved by the checker.

## Projection

Normalize a labelled list L of k parts to sum one. For T with total $s_T<1/2$ let $A(T)=a(T,1-s_T)$, the density after merging the complement into a giant. In particular $A(\varnothing)=0$. Define
$$e_T=\sum_{S\supseteq T,\,s_S<1/2}(-1)^{|S|-|T|},\quad B_T=(-1)^{k+|T|}e_T,\quad
\bar a(L)=1+\sum_T B_T(1-A(T)),\quad b=a-\bar a.$$
This is the r26_defect projection by expanding its two subset sums. For giant lists b vanishes. Its sign on balanced lists is unrestricted.

For $1\le j\le6$ take six arbitrary affine functions $f_j(s)=u_j+v_j s$ and put $f_0=0$. Let p denote the projection with $A(T)$ replaced by $f_{|T|}(s_T)$. On a fixed low-subset chamber
$$p(L)=c_L+r_L\cdot f,\quad c_L=1+\sum_T B_T,\quad
r_{L,j}=-\sum_{|T|=j} B_T(1,s_T),\qquad l_L=\sum_{T\ne\varnothing}|B_T|.$$
Here f in the dot product means the vector of twelve coefficients. All lists used have at most six parts in any low subset.

## Conclusion

It is impossible to meet the necessary excess if both conditions hold with a common f, $\epsilon=1/100$, $\delta=1/4$.

1. At each of the 86 test lists t in the JSON, normalize by its sum. Require the **mean** of $a-p$ over the open relative $\ell^1$ ball of radius $1/5000$ about t (in the sum-one plane, with normalized Lebesgue measure) to be at most $\epsilon l_t+\delta$.
2. Require $\nu[W(a-p-\epsilon l-\delta)]\le o(1)$.

For example it suffices to have $|A(T)-f_{|T|}(s_T)|\le\epsilon$ on relevant nonempty low sublists, with mean b at most $\delta$ in each ball and $\nu[Wb]\le\delta\nu[W]+o(1)$. Only the upper side of the balanced error is used. On odd grids use counting averages in the balls and a fixed f or uniformly bounded coefficients, allowing vanishing errors. Riemann convergence is needed only for affine functions and fixed piecewise smooth ordinary weights.

## Certificate

Each test ball is inside the positive simplex and avoids half ties by the two strict integer checks in the script. Its center is its barycenter by reflection, so the average of p is $p(t)$. Nonnegativity of a gives
$$-r_t\cdot f\le c_t+\epsilon l_t+\delta=:P(t).$$
The sign pattern of all low subsets is constant on the closure of each free cell from r24_middle.shapes. K is affine there, so a vertex test detects all 18 cells where W can be positive. For each of their 156 vertices v (with cell multiplicity), the supplied nonnegative rational weights satisfy
$$r_v+\sum_t w_{vt}r_t=0,\qquad P(v)-2+\sum_t w_{vt}P(t)<D_k,$$
where $(D_6,D_8,D_{10})=(3.862,13,55)$. Thus $p(v)-2+\epsilon l_v+\delta<D_k$ and interpolation gives this on the cell. The second condition now yields
$$\nu[W(a-2)]\le(3.862\cdot188103549+13\cdot1414+55)10^{-12}+o(1)
=.000726474343238+o(1).$$
This is short by .000010732119762. The tests allow unbounded pointwise a. Whether a general law must satisfy both conditions is open.

Run r27_chorus_affine.py beside the matching JSON and the three named inputs (including r24_middle.py). The verifier uses integer and Fraction arithmetic. Numerical LP support selection is unnecessary for replay. The --red control reuses these multipliers at $\delta=3/10$ and fails the aggregate excess gate. This only rejects that extension of this certificate.
