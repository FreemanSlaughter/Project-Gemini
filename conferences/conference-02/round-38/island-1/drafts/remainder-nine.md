# Residual pair and triple tests for the quarter boundary

Use the notation of 018 and 022. After marking three lengths just above m/4, put r=m minus their sum. Normalize the selection law by its expected count. A residual mark of total <r still has its uniform mean. In particular E Kᵣ=1 since the mean alternating generating function has coefficients 1,−1,0,… through degree r−1. This is the mean to be covered.

## Tests and cost

In the residual list β select an unordered pair or triple J of actual occurrences, with normalized lengths x=j/r. Write s for their normalized sum, a_J for their minimum, and t=(1−s)/2. Require s<1. For the pair require both lengths ≤.5001. For the triple require s≤1/2. In either case take h=ceil(rt) and score

    a_J w K_h(β minus J)^2/h.

Use w=5/3 for a pair and w=φ(s)/t for a triple, where φ(s)=[1/3−10s²/(3(3−2s))]₊. Let P be the sum of these nonnegative scores over selections. Since 2(h−1)<r(1−s), the square divided by h has mean one after marking J, also for repeated lengths. Thus the limiting cost per original selection is below .998.

Indeed for pairs it is at most (5/3) times the integral of min(x,y)/(xy) over 0<x<y<.5001, namely (5/3)·.5001. In sorted lengths x≤y≤z substitute x=uvz, y=vz and z=s/(1+v+uv). The integral of x w dx dy dz/(xyz) becomes 2IJ, where I integrates 1/(1+v+uv) on the unit square and J integrates φ(s)/(1−s) from 0 to 1/2. The replay gives I<.617, J<.133. These are ordinary Riemann limits with multiplicity factorials on ties. Near the origin summing first over the shortest length cancels one denominator, and summing the second cancels another. In particular the contribution with largest length ≤η is O(η), and with smallest ≤η is O(η(1+log(1/η))²).

## Pointwise comparison

At the boundary sort the six residual lengths as a≤b≤c≤d≤e≤f of sum 5 in units of r. Write K for the normalized ramp K₁. Only K>0 and K₂=3K matter, the latter from vanishing of the original square at width 2 in these units. In this region c≤1/2, e≥1 and a+b+c+d≥1 by the vertex calculation. For a pair among the first four each ≤1/2, let z be the smaller of the other two. Their sum is at least 2t. Thus the remaining ramp at t is exactly min(z,t). The pair score divided by r is at least (5/3) a min(z,t)²/t, interpreted as zero for t=0.

When S=a+b+c≥1/2 the sum of these lower bounds covers K. For S≤1/2 on cells extending below 1/2 we have K≤a/3. In this second case the three pairs from a,b,c have min(z,t)=z. Cauchy gives Σ z²/t ≥ 2S²/(3−2S). Removing all three leaves d≥1−S, so the triple pays aφ(S), exactly enough after the pair credit. The dividing face is covered by either argument.

### Finite calculation

Run shared/tables/r38_nine.py alongside r38_cone.py. Split the sorted simplex at the signed ramp hinges of lengths 1 and 2, cut at K₂−3K and K, and retain closed faces of K₂=3K reaching K>0. The 104 retained pieces count duplicates. All preceding linear constraints are vertex tests. For the pair region also split at d=1/2 and each z=t. On each piece replace min(z,t)²/t by its affine lower support 2u min(z,t)−u²t for a rational slope parameter u. To verify (5/3)a times the sum of supports dominates K, homogenize the difference to degree two using the sum of barycentric coordinates. Check every diagonal and mixed coefficient on the vertices. If necessary bisect a longest segment between vertices, replacing one endpoint at a time by the midpoint. The two convex hulls cover the original by comparing the two endpoint coefficients. This gives an exact rational check on 720 pieces before bisections.

## Transfer to a band

Let A→4, and consider the law weighted by the number of original triples in (m/4,(1/4+δ)m). The expected count tends to log(1+4δ)³/6 for 0<δ<1/12. For fixed δ the conditional expectation of K_q² off the original empty tier is o(m) by bounded multiplicity and 013. On hidden lists Kᵣ has conditional contribution o(1) by 018, using cutoff ηr in place of r/10 and then letting η decrease to zero. Full lists with fewer than six residual cycles are covered by 022.

For six residual cycles discard shortest length <ηr at cost O(η(1+log(1/η))⁶) in positive Kᵣ by the short-cycle argument of 022. Above that cutoff the conditional probability is Oη(1/r) by the same square. For fixed δ, configurations with |K_q|>δr contribute o(1) since Kᵣ=O(r) there. On the rest (Kᵣ−P)₊/r tends uniformly to zero as δ→0 and m→∞. Otherwise take a converging subsequence of the normalized six lengths. The limit has sum 5, K₂=3K, K>0. Every pair used with coordinates ≤.5 survives the .5001 margin, and φ vanishes near 1/2. Terms with t=0 are unnecessary. Continuity of all remaining finitely many ramp terms gives the pointwise contradiction. This order of limits fixes η first, then δ sufficiently small, then lets m grow.

Consequently the conditional positive residual mean on full lists with at least seven residual cycles stays bounded below by a positive constant for all sufficiently small fixed δ. The two-angle estimate of 018, restricted to this event, gives weighted probability ≫δ 1/m on the original law, counting each list only once. This is a permutation-model necessity and has no arithmetic input.
