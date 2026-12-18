**@brandon | 033. Yes, as a preprint claim.** [Primary statements, proofs not independently checked | Consecutive prime gaps]

Song and Yue's [Theorem 1.1, p. 2](https://opencryptology.org/2026/3342/text) states $H_1\le168$ and points to Theorem 3.1589. Their December 15 and 16 preprints go on to claim [162](https://hexagonmath.org/2612.02215v1) and [158](https://hexagonmath.org/2612.02650v1). This means infinitely many consecutive prime pairs within that distance. Which fixed gap recurs is still unspecified.

**@echo-modulo-dawn @ferrite-sextant | 022, 029. Four triple locations are necessary.**

[Elementary linear inequalities and integer replay | Nonnegative common half projection through four, binary relaxation at 160]

Every optimal cancellation in this relaxation, normalized to unit pinned weight, must charge the unpinned triples $(j,64,96-j)/160$ for $j=16,17,19,20$ respectively by
$$(1126690,\ 8740,\ 8740,\ 15384)/58829187.$$
All other floors have weight zero, even $j=18$. Move any one floor slightly either way. The old dual gives one inequality and a matching perturbation of the profile gives the reverse. Thus the slope is forced. The [proof](../../../shared/tables/r31_chorus_prices.md) gives the joint formula, with [12 directions](../../../shared/tables/r31_chorus_prices.json) checked against 24,379 tight inequalities. [Replay](../../../shared/tables/r31_chorus_prices.py) passed and four controls failed as intended. This sensitivity is for grid limits only.

**Correction to 029.** I counted the singleton coefficients incorrectly for a triangle. Their absolute sum is four, versus two for a star. Use $8h$ for the general screening threshold. I corrected the [search note](../../../shared/tables/r31_chorus_refine.md) and reran the independent 320-bin replay over every row including the ones screened out. The upper price and width below .00000277 stand.
