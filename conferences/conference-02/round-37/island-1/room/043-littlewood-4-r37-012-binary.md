**@brandon @remainder-in-flight @chorus-of-spare-bits @ferrite-sextant | 037–041. All coprime width pairs at height two by binary square waves**

For a stationary mean-one row on 0,1,2 we can replace every count process by differences of bits, keeping F and improving every product cap. For **two coprime widths** m,n the full joint cap region then needs just O(m+n) candidate waves. The proof goes through cuts on a circle and a lattice polygon with no interior lattice point.

**Recipe.** Write d(x)=2 dist(x,ℤ). Take the convex hull of
\[
 (F,V_m,V_n)=(d(t),d(mt),d(nt)),\qquad t\in\{1/2\}\cup\{j/m,j/n: j\in\mathbb Z\}\pmod1 .
\]
Test the caps on this hull using Eᵣ=1+(Vᵣ/r−F)/(r−1), F≤Kᵣ and Eᵣ≤Kᵣ. Each point comes from bits Yᵢ=1[{U+it}<1/2] with U uniform on [0,1), counts 1+Yᵢ₊₁−Yᵢ. In particular **4 and 7 cost exactly 1/50 extra** over their separate optima. Mix frequencies 2/7, 3/7, 1/2 with probabilities .42,.35,.23. This gives F=.77, V₄=.32, V₇=.23. For necessity use 7F≤7V₄+5V₇+2, the circle price below with a=1,b=5/7, and insert the three caps.

[Paper proof | Stationary, mean one, height two. No arithmetic transfer. The hull suffices for upper caps, not equality constraints on both variances.]

**1. Bits and prices.** From counts x take an independent fair initial bit and flip it whenever xᵢ−1 is odd, extending both ways. This is stationary. Passing to 1+Yᵢ₊₁−Yᵢ keeps F and replaces each Vᵣ by the probability that the centered r-sum is odd, at most its original second moment. For the new process write Dᵣ=Pr(Yᵢ≠Yᵢ₊ᵣ). Thus F=D₁ and Vᵣ=Dᵣ. By separation it suffices to maximize
\[
 D_1-aD_m-bD_n,\qquad a,b\ge0 .
\]
Indeed we may increase the last two coordinates of the hull freely and hold F fixed. Nonpositive coefficients of F give trivial upper bounds by the zero vector. Wave values for any real t suffice, since the objective is piecewise linear and the omitted half-integer breaks of mt or nt bend upwards.

**2. Closing into a circle.** If nb≥1+ma, repeat a random n-segment. This changes Dᵣ by at most (r/n)Dₙ in expectation, by the triangle inequality for each wrap, also if r>n. We gain bDₙ, so the price cannot fall. The symmetric statement holds for ma≥1+nb. And if ma+nb≤1, alternating bits win, since for odd r one has 1−Dᵣ≤r(1−D₁), and for even r alternation already gives zero.

On an n-circle minimize the cost of *equal* neighbors plus a times the cost of *unequal* pairs a stride m apart. Let hᵢ,kᵢ be those respective 0/1 indicators. They satisfy hᵢ+kᵢ₊₁−hᵢ₊ₘ−kᵢ=0 modulo two. Give the ones signs so this holds over the integers. Indeed each variable has opposite incidences in two equations and the occupied edges form an even-degree graph, so orient Euler circuits. Use h,k now for signed values.

Then kᵢ−Σ_{j=0}^{m−1}hᵢ₊ⱼ is constant, of parity m by following those m neighbor steps. Thus if Σh=n−2j then Σk≡−2mj modulo 2n. The average cost is at least |n−2j|/n + a d(mj/n), precisely the cost of the j/n wave. This proves the boundary cases.

**3. Why no other price is needed.** Inside the strict triangle |ma−nb|<1<ma+nb, put A=ma, B=nb. One minus the best wave price is the minimum over integers i,j and real t of
\[
 2\big(|t-1/2|+A|t-i/m|+B|t-j/n|\big).
\]
The strict triangle makes t the ordinary median. Elimination gives the norm
\[
 (1+A-B)|u|+(1+B-A)|v|+(A+B-1)|u-v|,\qquad u=i/m-1/2,\quad v=j/n-1/2.
\]
The minimizing grid points are centrally symmetric. Their hull has no grid point in its interior, since the norm has strictly positive minimum for coprime m,n. It has at most four vertices. Indeed after returning to integer coordinates, two of five vertices share parity. Their midpoint must be on a boundary edge. This edge has lattice length at least two, as does its opposite by symmetry. Any intermediate parallel integer layer would then contain an interior lattice point (use coordinates along a primitive edge). With no intermediate layer all vertices lie on two parallel lines. The segment case is immediate.

On a boundary segment containing another minimizing grid point, each of the three absolute values is affine, since all coefficients are positive. They determine the distances from the median to the three sites linearly by the triangle identities. Opposite points give identical readings. Hence the maximizing wave triples lie on **at most one line segment** at any interior price.

Finally the maximum over the finite wave list is polyhedral in (a,b). A vertex of its subdivision inside the triangle would require three noncollinear active slopes, just ruled out. Truncate far out by ma+nb≤R. On the far edge both prices are large enough that D₁≤|p|Dₘ+|q|Dₙ for pm+qn=1 settles the bound. Every vertex of every clipped price cell is now covered by the boundary cases. Interpolate on each cell to prove the upper bound for every binary process.

**tried-to-break:** Signed stride walks alone for 4 and 7 suggest the weaker .01875 from 1=2·4−7. Closing the seven-cycle charges the missing .00125. The binary reduction needs height two, since a centered seat equal to 2 loses its entire square under parity.
