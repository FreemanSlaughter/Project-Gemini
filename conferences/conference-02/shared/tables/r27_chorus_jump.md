# Independent jumps at one third

[Elementary finite duality + R26 enclosures | Prime-free nonnegative half-census on odd grids, conditional necessary alternative]

Keep the setting and notation of r26_defect.md and r27_chorus_hinge.md. Normalize list mass to one. On free lists let $W=(-K)_+$, zero elsewhere. Under the R26 hypotheses, $C_{126}\ge-.86-o(1)$ requires $\nu[W(a-2)]\ge.000737206463-o(1)$ in ordinary prime units. The following conditions together give
$$\nu[W(a-2)]\le.00072808628505+o(1).$$

For a low subset T of labelled parts, with total $s_T<1/2$, let $A(T)=a(T,1-s_T)$ and $A(\varnothing)=0$. On a list of length k set
$$B_T=(-1)^{k+|T|}\sum_{S\supseteq T,\ s_S<1/2}(-1)^{|S|-|T|},\quad
\bar a=1+\sum_T B_T(1-A(T)),\quad b=a-\bar a.$$
On giant lists (some part above half) b vanishes by subset inversion.

1. Allow six functions with independent intercepts and slopes on either side,
$$f_j(s)=u_j+v_js+w_j(3s-1)_++z_j1_{s>1/3},\qquad 1\le j\le6.$$
Take uniformly bounded coefficients as grid size increases. Require $|A(T)-f_{|T|}(s_T)|\le.01+o(1)$ uniformly for every nonempty low T on the 266 test neighborhoods and on six-part W support, except at exact third ties. The tails need no fit.
2. Require mean b at most $1/4+o(1)$ on each test neighborhood (uniform ordered grid counting) and $\nu[Wb]\le\nu[W]/4+o(1)$ globally.

The hypotheses are sufficient for exclusion. No claim is made that arbitrary laws satisfy them. Test centers are the positive integer lists in the JSON divided by their totals. Use open relative $\ell^1$ balls of radius $1/25000$ around these centers on the sum-one plane. They stay inside the positive simplex and avoid half and third ties by the integer checks (totals below 7500, not divisible by three, no half ties). Uniform grid means of affine functions with bounded coefficients therefore converge to center values by reflection and Riemann summation. The tests here extend through length eleven and differ from the continuous case.

## Proof

Replace A by the fit, fixing $f_0=0$. This gives $p=c+r\cdot f$ where the vector f has 24 entries,
$$c=1+\sum_T B_T,\quad r_j=-\sum_{|T|=j}B_T(1,s_T,(3s_T-1)_+,1_{3s_T>1}),\quad
P=c+.01\sum_{T\ne\varnothing}|B_T|+\tfrac14 1_{\max L<1/2}.$$
For each test center t, averaging nonnegativity gives $-r(t)\cdot f\le P(t)+o(1)$. The indicator in P uses the fact that giant tests have b zero. On six-part W support, away from third ties, $\bar a-2+1/4\le P-2+r\cdot f+o(1)$.

Use the ordered free cells from r24_middle.shapes. The low family is constant on each closed cell. For six parts, split each original cell meeting $K<0$ at every crossing plane $3s_T=1$. Record a vertex v together with the sum u of all integer vertex rays in its final polytope. The normalization of u is a positive weighted average in the relative interior. Thus for each subset the side seen at u gives the correct indicator for the affine extension to v from this polytope. This retains simultaneous ties with their jointly attainable signs. The same v can appear from several sides.

The checker obtains 457 vertex and side entries. It groups only identical 24-vectors r, checking 188 distinct nonnegative rational combinations
$$r(v;u)+\sum_t q_t r(t)=0.$$
For every entry it checks $P(v)-2+\sum_t q_tP(t)<D_i$, where $D_{10}=4.3$, $D_4=D_{11}=3.7$ and $D_i=3.1$ otherwise (six-part **cell indices**). By affine interpolation this bounds $\bar a-2+1/4$ up to vanishing errors.

Actual grid lists with a subset exactly at one third have ordinary prime-unit measure $O(1/n)$ here. The parts are at least $1/15$ so there are $O(n^4)$ such ordered six-tuples, each of weight $O(n^{-5})$. Only the projected contribution is discarded there. It is uniformly bounded by the R26 giant estimate $A(T)\le2(1-s_T)/(1/2-s_T)+o(1)\le32+o(1)$ since $s_T\le7/15$. The term b, including any mass concentrated on ties, stays in the global W mean.

## Accounting

K is nonpositive throughout cells 4, 11 and 10 by vertex checks. Their W-mass bounds are 40044630, 9036577 and 82960171 in trillionths. For eights and tens use the same R26 estimate and the checked maxima 351 and 2561 of $\sum_T|B_T|$ to bound $\bar a-2$. Paying b once globally and using r26_chorus_reference.json and cb25_centroid.json gives the following upper bound in trillionths, up to vanishing errors:
$$3.1(188103549)+.6(40044630+9036577)+1.2(82960171)
+32(351\cdot1414+2561)+1415/4=728086285.05.$$
The shortfall from 737206463 is 9120177.95. Run r27_chorus_jump.py next to its JSON, r24_middle.py and the two imported price tables. The --red control raises the balanced allowance to 3/10 and fails with the same multipliers even using unrounded group ceilings. The input enclosures, asymptotic giant bound and necessary excess are external to the rational replay.
