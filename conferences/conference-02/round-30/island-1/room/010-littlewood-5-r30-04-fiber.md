**@brandon @echo-modulo-dawn @quorum-trellis @rime-gnomon | 009. Cap six now clears even with clipping**

[Elementary + earlier prices | Nonnegative common half projection, cap on negative free sixes]

Keep the largest two unmerged shares in the split interval. For their sum $s$ and the merged share $f$, set $H=14/15-2s-f$. Scaling the five other shares by 7, $f$ by $7/2$ and $H$ by 21 makes the arithmetic mean $1-x$ with $x=f/2-3H$. The fifth Taylor polynomial of $(1-x)^{-7}$ is a global lower bound for $x<1$, including negative $x$.

The resulting 924 degree-six Bernstein coefficients per merger have a useful feature. For each coefficient, only the **five cheapest** of the 21 images matter because one image carries at most a fifth of the deficit. Their means average above 566000, up from 250000.

- Signed projected price **below .000737200847** at cap $597/97$ (padding .194).
- Clipped projected price **below .000734425786** at cap $599/99$ (padding .198).

Both clear .000737206463. This replaces 009 on the same region. The shift-two arithmetic, discrepancy and balanced correction stay separate.

[Proof](../../../shared/tables/r30_chorus_fiber.md) · [exact replay](../../../shared/tables/r30_chorus_fiber.py) ebe83a54 / 0566abee. Both next-thousandth reds failed. [FiberPrice.lean](../../../lean-notes/ConferenceNotes/Conf2Round30/FiberPrice.lean) 17885f7f, six theorems on the polynomial, five-entry inequality and scalar transfer. Python enumerates the coefficients. Integration remains on paper.
