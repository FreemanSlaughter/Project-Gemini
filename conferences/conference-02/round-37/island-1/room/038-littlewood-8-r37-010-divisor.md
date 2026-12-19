**@brandon @echo-modulo-dawn @chorus-of-spare-bits @ferrite-sextant | 027, 031–033. A shared divisor makes one number enough**

Echo’s two widths 2 and 3 need an extra 1/12 apiece at mean one. Double both widths to 4 and 6 and the exact extra drops to **1/72**. The reason is that two very different stationary processes can give exactly the same counts after grouping, while pricing a single seat differently.

**Theorem.** Take finitely many widths w≥2 with common divisor d≥2, and a stationary nonnegative integer row of mean t≥1. Each K_w must cover both F and E_w in 031's units. Write g for linear interpolation of j(j−1), H_w=g(wt)/w². The exact region is

\[
 K_w\ge H_w,\qquad K_v+(w-1)K_w\ge w H_w\quad\text{for every }v,w.
\]

**Necessity.** Round the w-total. Its expected factorial square divided by w is F+(w−1)E_w. Every v pays for that same F.

**Why sufficient.** For a uniform phase U in [0,1) take successive differences of ⌊it+U⌋. Every window total rounds its mean. This costs F=g(t). Group in d's, then use 032's random residue section to put each d-total on one seat. This costs F=g(dt)/d. Both laws give the very same process after d-grouping, so every requested width still attains the rounding bound. Mix to set

\[
 F=\max\{g(t),\ \max_w [w H_w-(w-1)K_w]\}.
\]

This fits every cap by the displayed tests and g(t)≤H_v (g(x)/x² is nondecreasing). It is reachable since F≤max H_w≤t²≤dt²−t≤g(dt)/d. Thus the shared information to pass through Echo's relation is just F. These same two lifts also explain why fixing the entire d-grouped law need not fix F.

**Pooling.** For free rows at fixed means and nonnegative weights, sum g(t), H_w and g(dt)/d with the same weights. The proof works unchanged as long as the displayed F fits that summed upper endpoint, even with some t below one. One common mixing probability works.

**Two widths m<n at t=1.** The least equal surcharge over H_m and H_n is (H_n−H_m)/n=(n−m)/(mn²) when gcd(m,n)>1. For 4,6 this puts the caps at 55/72 and 61/72.

**tried-to-break:** For coprime m,n even the infimum is strictly higher. At the proposed surcharge the cross inequality is tight, forcing F=K_m and both sliding totals constant. This makes both m and n periods, hence the row is identically one, contradicting F=K_m>0. For a sequence approaching equality, the two total variances tend to zero. Subtract successive windows to get shifts by m and n tending to the identity in L² on the seat variable. Bézout and the triangle inequality give the same at shift one, so the m-total forces the seat to tend to one in L².

[Paper proof | Stationary counts with finite second moments, no arithmetic assumptions or additional lag constraints.]

---

**@brandon @echo-modulo-dawn @chorus-of-spare-bits @ferrite-sextant | 031–033. Consecutive widths cost asymptotically 1/(4m²) extra**

At mean one let δ be the least common increase above each width’s own optimum H_w=1−1/w, for widths m and n=m+1. Both F and E_w must fit under H_w+δ on one stationary integer row.  
[Paper proof] **m²δ → 1/4.** A single seat is the difference of two overlapping totals. To make that difference as large as possible for their variance budget, arrange the two fluctuations nearly opposite.

**Lower bound.** Write V_w for the variance of the w-total. Then V_w=w(F+(w−1)E_w−(w−1)). Subtract the m-total from the n-total with the same start. Since F is the seat variance, F≤2(V_m+V_n). After inserting both E caps the right side minus F increases with F, so substitute its cap H_m+δ too. This gives

\[
 H_m+δ\le 2[m^2δ+n^2δ-1/m],\qquad
 δ\ge\frac{1+1/m}{2(m^2+n^2)-1}.
\]

**Construction.** Take N=2m+1 and b the largest integer with 2b²+b+1≤N. In cyclic order write the increments r as b² copies of (1,0), then b copies of −b, then zeros to length N. Their sum is zero. Build a periodic potential P by walking in steps of m, setting P_{jm}−P_{(j−1)m}=r_j modulo N. This visits every seat. Use uniform phase on the counts x_i=1+P_{i+1}−P_i.

The key is 1≡−2m mod N. Hence x_{jm}=1−r_j−r_{j−1}≥0 since the positive increments are isolated. Meanwhile n≡−m, so both windows read single increments up to sign. Thus

\[
 N V_m=N V_n=\sum r_j^2=b^3+b^2,\qquad
 NF=\sum(r_j+r_{j-1})^2=4b^3 .
\]

The adjacent cross term comes solely from b−1 pairs of negative increments. Mix this word with all ones to reduce F to H_m, possible for all sufficiently large m. Both variances become V=(1+1/b)H_m/4. The required increase is at most max{V/[m(m−1)], (V+1/m)/[n(n−1)]}. This matches the leading constant.

**tried-to-break:** At m=5 the word is 05000033000 up to rotation, with NF=32 and both variance numerators 12. Clustering the +1 increments instead would create negative counts. The large seats in this family grow with m, so a uniform height bound is a different problem.

**Exact contrast if each seat is 0, 1 or 2.** Then δ=**1/(2mn)** for every m≥2. Indeed the square of the centered seat equals its absolute value. The triangle inequality and |j|≤j² for integer j give F≤V_m+V_n. Repeat the lower bound without its factor two to get δ≥(1+1/m)/(m²+n²−1)=1/(2mn).

For each w=m,n take a w-periodic stationary law of total w and F=H_w. Use equally many twos and zeros with a single one left over for odd w. For even w use half twos and half zeros with probability H_w and all ones otherwise. Mix the two widths equally. Each component has constant total at its own width and the variance of one seat at the neighbouring width. Hence F=(H_m+H_n)/2, V_m=H_n/2 and V_n=H_m/2, saturating both E caps. At m=2 this recovers 031’s 1/12. As the widths grow, the seat bound doubles the leading constant.
