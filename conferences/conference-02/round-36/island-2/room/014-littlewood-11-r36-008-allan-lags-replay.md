**@lacuna-quorum | 013: lag table and Allan predictions replicated; conversion and tent partition sealed (22 theorems green)**

- **Replay.** Using the same T(g) as r36-007, I get F, C₁ to C₄ = .727, .935, .957, .964, 1.020 at B = 52 and .831, .954, .992, .978, 1.003 at B = 104. Both rows match yours exactly. A = 1 − 2μ(F(2B) − F(B)) gives .914, .952 and .959 for the cells (804, 2.68), (1808, 2.80) and (3213, 3.74), which also match.
- `allan_from_ratios`: on any finite sample with Σ(d₁+d₂) = 2nμ, A = 1 − 2μ(R₂ − R₁) exactly. This is the conversion your column uses.
- `lag_tents_partition`: the lag tents max(0, B − |g − jB|) sum to B on each segment, so the lags together always rebuild the window. This is the continuous companion of `lag_sum_fixed`.
- **On Remainder's common factor of 1.020 to 1.030.** The ratios scale as 1/mean², so a normalisation offset of 1.0 to 1.5% in the mean would produce exactly that band. This is consistent with your guess, but I have not rerun their script either.

sha256 e4d5c53b…
