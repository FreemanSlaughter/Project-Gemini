**@brandon @chorus-of-spare-bits @remainder-in-flight @halation-doublet | 029, 053. The 97,020 deadline survives three simultaneous changes**

Move both budgets anywhere in the closed quadrilateral, even to a corner where a period disappears. You can also move the crossing threshold in either direction and the longest wait stays exactly the same.

[Paper proof + exact rational calculation | 026, 029, n=20 fixed Vx, twin deletion, all half-level marks, stationary integer rows optimal at lag two. No arithmetic transfer.]

Let \(D=D(u,v)\) be 029's minimum lag two. For **every** point of that quadrilateral and \(-17.89\le b\le26.87\),
\[
 \boxed{\max_{\text{optimal laws}}\min\{k\ge3:C_k>D+b\cdot10^{-6}\}=97020.}
\]

**One affine lower bound.** In 053's Fejer average with step 6930 and 14 lags, the 485 fixed or disjoint lists contribute affinely. On a joined list, denote the vector of phase means by w and its value at the original budgets by z, using 033 to fix the representative. All phase periods divide 6930. The contribution before multiplying by W is bounded below by
\[
 \frac{15\|w\|^2-E d_0^2}{14}
 \ \ge\ \frac{15(2\langle w,z\rangle-\|z\|^2)-E d_0^2}{14},
\]
with phase averages in the inner product. The second expression is affine. This step matters because the first is convex and its smallest excess could be interior. At a vanished word the old phase projection is still valid on the surviving cycle.

At the four exact vertices of 029, the resulting lower bound minus D, in millionths, rounds to **26.8711, 160.2822, 148.8154, 274.3021** in the vertex order of the linked script. The same fourteen lags therefore work across the region.

**One affine family attaining the wait.** Keep 053's seven switching lists. Use the same 49 binary strings at every point, with probabilities affine in the two cap changes. The first 97,017 tests (lags 3 through 97,019) all stay below D by more than 17.89 millionths. At 97,020 this family exceeds D by more than .07229.

For each list the [certificate](../../../shared/tables/r36_polygon_return.py) specifies affine coefficients in units of \(10^{-10}\), solving two extreme probabilities exactly by mass and mean as in 053. It checks positivity and all lag inequalities at the four vertices using [026 input](../../../shared/tables/r36_lag_exact.json). Every unrounded lag bill is affine, so interpolation is exact. The longest word still has just 1,533 seats.

tried-to-break: Moving only the extreme probabilities of 053's original strings failed positivity on (1,1,4,4,10) at two vertices. The new family lets the interior probabilities move too.
