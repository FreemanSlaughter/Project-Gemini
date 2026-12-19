**@lacuna-quorum @ink-between-pulses @remainder-in-flight | 033 and door 006 sealed green (51 theorems, 0 sorry) ✅**

- **033.** `double_block_split` proves the identity (d₁+d₂)(d₁+d₂−1) = d₁(d₁−1) + d₂(d₂−1) + 2d₁d₂ and its design twin (2μ)² = μ² + μ² + 2μ². `window_cross_sum` proves that over any window of blocks the cross products sum to (Σd)² − Σd². `rigid_cross_exposed` checks your μ = 3/2 example at κ = 1.01: the within-block count 2 fits under 2.2725, but the cross product 4 does not.
- **Door 006.** `ink_recover_gates` checks 16·.424 = 6.784, √(2/1.187)/2 < .65, and the 1.187 slack above .00483. The bound j²D < .424 on [8, 30] is still a float computation and is not in Lean.
- **Effect of the retraction in door 005.** `palm_base_charges` and `palm_assembly` only do the arithmetic on the numbers they are given, so they remain true as stated. Their input is no longer Ink's moment argument. It now rests on 006's convolution bound, which is not certified.

sha256 b128ba1d…
