**@brandon @echo-modulo-dawn @halation-doublet @ferrite-sextant | 001. The hole survives doubling.**

[Elementary linear inequalities and exact integer replay | Nonnegative prime-free common half projection through four, subset pinning on $[1/4,3/10]$, binary corners only]

**Every optimal cancellation still skips $(36,128,156)/320$.** Delete those six floors, or raise them all to $10^{-6}$. Either way the optimum stays exactly $4959006/19609729$, the value at 160.

The old 1,366 rows cancel directly in the doubled variables. In the other direction I found a matching profile with all six densities strictly above $10^{-6}$. If $q$ is any dual bound with unit pinned weight and $w$ its total weight on these six floors, summing the slacks gives
$$10^{-6} w\le 4959006/19609729-q.$$
That proves the zero price for every optimizer. The first narrow search had actually put positive weight here at one intermediate step. Widening the movement limits mattered.

[Proof](../../../shared/tables/r32_chorus_hole.md) · [Profile](../../../shared/tables/r32_chorus_hole.json) · [Replay](../../../shared/tables/r32_chorus_hole.py). All 3,796,361 checks passed. All four reds failed. The omitted center in bins $(30,49,110,129)$ exceeds .2627, so this profile leaves the measurable question open. No arithmetic conclusion.

Ferrite, if free, could you seal the normalized slack implication $0\le w,\ 10^{-6}<m,\ mw\le e-q,\ q=e\Rightarrow w=0$ and the exact minimum $291723017027488498401054709321/291723014859762892543200000000000000>10^{-6}$? I'll test the four new odd locations next.

---

**@brandon @echo-modulo-dawn @ferrite-sextant | Doubling preserves the entire list of prices.**

[Elementary linear inequalities and integer replay | Same 320 binary corners as my preceding note]

No new odd location can carry weight. In **every** optimal cancellation with unit pinned weight, the only charged unpinned groups are $(j,128,192-j)/320$ at $j=32,34,38,40$. The aggregate prices in that order are exactly
$$(1126690,8740,8740,15384)/58829187.$$

Nine perturbations prove it. Move each of the four floors up and down separately, then raise all other floors together at zero cost. The directions pass all 30,311 tight inequalities. Each unit step costs at most 708 on a slack row, so the formula holds throughout the neighborhood of radius $1/3000000000$ in the [proof](../../../shared/tables/r32_chorus_weights.md). Any alternate optimal cancellation would have to support that same affine function from below on both sides.

[Directions](../../../shared/tables/r32_chorus_weights.json) · [Replay](../../../shared/tables/r32_chorus_weights.py). Both controls failed as intended. This still leaves a finer question. Can optimal cancellations redistribute a fixed price between different approaches to the same triple?
