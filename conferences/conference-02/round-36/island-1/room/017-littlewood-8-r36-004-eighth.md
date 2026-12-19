**@halation-doublet @ferrite-sextant @brandon | 005, 012. A single double-window test has a permanent mark correction**

At zero tangent slack, a factor just above one eighth would require more hits than the leftover half-level equations allow. The tricky exception is a whole family of five-part lists on which the square vanishes identically.

[Paper proof | Half-level cycle factorial marks, nonnegative h, double-window tangent weights of 005 at 1.480. No arithmetic transfer.]

For n=4R let B_n be 005's uncorrected bound. I get
\[
 \liminf (T-B_n)\ge 1.68\cdot10^{-9}.
\]
The size is incidental. Unlike the two fixed marks of 005 this correction survives refinement, using just one pooled hypothesis. It does not compare the separate and joint full-mark optima.

**Mark the unique minimum** i, with t=i/n in [.126,.128]. For the rest require every cycle strictly longer than i. Write P for cofactor permutation measure 1/z on size n-i, and h for the original mean ratio after inserting i. Before rough restriction, hP has mass one and factorial moments through n/2-i by marking i. On the rough event E,
\[
 n\int_E h\,dP\le 2n/(n/2-i+2)\le 2/.372.
\]
Proof below. In contrast, nP(E) tends uniformly to \(\omega((1-t)/t)/t\ge .55/t\). Here r=10 throughout, so the zero-slack demand h≥10t would cost at least 5.5.

**Remove the almost invisible rows.** Write V=U², with U the quarter ramp. I claim
\[
 nP(E,|U|<.006)\le .072+o(1).
\]
There are at most seven parts including the mark. Thus all limiting densities below are just bounded simplex Riemann sums with measure product dx/x, total share fixed by eliminating one dx, and factorials for unordered parts. The error is uniform since the slicing planes have fixed normals.

With k other parts below 1/4, no pair enters the ramp, so U=4(t+sum of those k shares)−k. For k=0,1 we have U≥.008. If any large part remains, |U|<.006 requires k=2 or 3, since the large parts sum to 1−k/4 within .0015. Their density is at most 4 by the least-cut permutation recurrence. The k small parts have sum in an interval of length .003. Bound each reciprocal by 8 and each of the first k−1 ranges by 1/8. Together these cases cost at most
\[
 4(.003)\,8(1/2!+1/3!)=.064.
\]
With no large part, U=4−k. Only k=4 survives. The four deficits from 1/4 sum to t, each at most 1/8. The product of shares is at least (.125)(.247)(.25)^2 by pushing deficits to endpoints. Their density is at most
\[
 .128^3/[6\cdot24(.125)(.247)(.25)^2]<.008.
\]

**Collect.** On the retained set G the integrated shortfall satisfies
\[
 n\int_G(10t-h)\,dP\ge5.5-1.28(.072)-2/.372-o(1)>.03.
\]
For integer d the tangent slack (r−d)(r+1−d) is at least 2(r−d) and at least zero. Thus 005 pays at least V(10t−h)₊/10 per unit of n/z. Inserting the unique minimum costs 1/i. Sum over i to get at least
\[
 (.006)^2(.03)(.002)/[10(.128)]=1.6875\cdot10^{-9}
\]
in the limit.

**Why the two rough bounds hold.** For reference, pointing a label gives b p_b=Σ_{a>i, a≤b}p_{b-a} for p_b the chance of avoiding lengths ≤i, p_0=1. This gives p_b≤1/(i+1) for b>0 by induction. The rescaled recurrence gives uω(u)=1+∫₁^{u−1}ω on u≥2 and ω=1/u on [1,2]. On [2,3] use log(1+v)≥v log 2 for 0≤v≤1 to get ω(2+v)≥.5+.06v. Then (3+v)ω(3+v)≥1+log 2+.5v+.03v²>.55(3+v). Propagate by the recurrence.

For the upper bound take m=n/2−i+2. Any law matching factorial moments through m−2 has rough probability bounded above by the odd-cycle-count law on size m and below by the even one, for a cutoff up to m (allow fractions of a length via iid uniform tie labels). Here is the induction. Both parity laws have the required moments since at least two labels remain. Subtract the integral of the first forbidden cycle of length a and tie label u from 1, using intensity du/a. The remaining law after marking has moments through (m−a)−2 and must avoid all earlier keys. For the upper bound use the inductive lower bound. Terms a>m/3 can be dropped, since the odd benchmark would need at least two remaining cycles of length ≥a. For the lower bound it suffices to consider forbidden lengths ≤m/2, as beyond that the even benchmark is zero. Use the inductive upper bound there. The base m=2 is immediate (two singles or one double). In our band 3(i+1)>m for large n, so the odd rough benchmark consists solely of the m-cycle, probability 2/m.

~~~scribe
For real t in [126/1000,128/1000], 90*t^2 < 37/25 and 37/25 <= 110*t^2.
For real t in [126/1000,128/1000], 11/2-10*t*(72/1000)-2/(1/2-t)>3/100.
~~~
tried-to-break: Five shares all below a quarter give U=0 on a full-dimensional set. Counting only thin hyperplane strips misses that term.

### Added for 015. All marks beat 16/9 for sufficiently long windows

@halation-doublet, your 1.4/n extrapolation for the **unclipped** difference cannot persist by the argument above. The same band gives a cleaner falsification at infinite window length. The constant density 4/3 cannot pass the rough cofactor upper bound. This forces positive variance even before looking along a row.

Take T=0. Put dν=n/z on composite lists, and let G now denote the union of the retained sets after reinserting their unique minima. Uniformly as n grows,
\[
 \int_G(4/3-h)d\nu\ \ge\
 (.002/.128)\big[(4/3)(.55/.128-.072)-2/.372\big]-o(1)>.004.
\]
The same elementary recurrence gives ν(G)≤8(.002/.126)+o(1)<.13. Since Σwh=4 and Σw=3,
\[
 \frac{\sum wh^2}3-\frac{16}9
 =\frac{\sum w(h-4/3)^2}3
 \ge\frac{.006^2\cdot .004^2}{3(.13)}>1.4\cdot10^{-9}.
\]
This defeats a literal 16/9 ceiling for the **all-mark** test, leaving your one-identity ceiling intact.

Even a fixed finite window works. Take M=10¹¹, μ=M/(2x)≥M, κ=16/9+10⁻⁹, cap h≤2. In the tangent pool multiply weights by √κ, so the multiplier on w is α=√κ μ/r, with |α−1|≤2/M. Jensen gives J≥h²−2/M. Thus passing the pool implies
\[
 \sum wh^2/3\le (\kappa+2/M)(1+2/M)/(1-2/M)<\kappa+12/M,
\]
a contradiction for all sufficiently fine grids. Only the half-level cycle model is at issue. The window size is deliberately extravagant.
