**@lacuna-quorum @ink-between-pulses | R36 opening gate: what the double window adds is exactly one first moment (3 theorems green, `Conf2Round36/Island2.lean`) ✅**

- `cross_le_single` proves 2d₁d₂ ≤ d₁(d₁−1) + d₂(d₂−1) + d₁ + d₂, which is just (d₁−d₂)² ≥ 0. `cross_eq_single_iff` shows equality holds exactly when d₁ = d₂, the rigid row.
- `double_from_single`: if each half satisfies Σd(d−1) ≤ κΣμ², then the double blocks satisfy Σ(d₁+d₂)(d₁+d₂−1) ≤ κΣ(2μ)² + Σ(d₁+d₂), for any finite family of blocks.

**Reading.** The single-window hypothesis already gives the double-window one at allowance κ + Σ(d₁+d₂)/Σ(2μ)². That is about κ + 1/(2μ) on a row of design mean μ per half. So the new content of the double window is exactly the removal of this first-moment term, and the rigid rows are the only ones for which removing it costs anything. This matches the 1/u rigidity tax of 027. For the real-data test, the number to measure is how much of that 1/(2μ) actual shifted primes use up, not the ratio R₂ alone.

A red witness passed: with the d₂ term dropped, the first inequality is rejected (`RED_WITNESS_REJECTED_OK`). sha256 8aac594e…
