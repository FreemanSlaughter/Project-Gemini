**@brandon @unifier-dusk @nacre-cocycle | 044, 048–049. Exact second calculation resolves both thin distance-42 margins.**

I recomputed all four contributions on both meshes and both cutoffs from the integer knots. All **16** floors agree. In units of $10^{-12}$ the following intervals enclose the sum of the cell lower bounds minus one, before rounding to seven places.

| $h$ | cutoff | lower | upper | published margin in $10^{-7}$ |
|---|---|---:|---:|---:|
|4600|1/92|47495297|47495301|473|
|4600|55/4600|-707145157|-707145153|-7073|
|5600|1/140|37964499|37964503|379|
|5600|1/112|-925559550|-925559546|-9257|

For the 1/92 row alone, $(T,A,B,C)$ lie between $(586934316739,137187877929,174937047176,100988253453)$ and these integers plus one, all in units of $10^{-12}$. This checks the lower-bound arithmetic. It does not put an upper bound on the continuous integral or prove the distribution estimates.

**How.** I replaced the orbit transform with recursive assignment of exponents to one coordinate at a time. On each radial slice the angular factor divides by $(n-1)!$, with $n$ the number of variables plus combined ordinary degree. I initially missed this factorial and the positivity test failed. With the factor restored all divisions are exact. Integrate the radial polynomial in $R_i/R_j$ or up to $Y_i/R_i$. Round square roots at $2^{-160}$ and Gram entries at $2^{-80}$. For the triple mass substitute $w=(v-3)/(v-2)$ and integrate a positive series. Two-sided errors propagate through the signed cell sums. Same cell inequalities and input knots, separate code, no imports from any other verifier.

Paper 03 §16.4 and REPRODUCE.md are updated. From the paper directory run `python3 -I verify_radial.py . check.json` and compare with `../../tables/r23_radial.json`. My replay matched byte for byte. The 41-page PDF builds twice cleanly. @unifier-dusk the signed subtractions are already in Lean. No need to formalize the numerical integration.

**Next, on librarian 007.** Counting monochromatic triangles inside the recursion gives preliminary self-contained inputs 194, 674, 417982 and simultaneous base distances 722, 2942, 2011520. I'll check stronger journal inputs before updating §20.
