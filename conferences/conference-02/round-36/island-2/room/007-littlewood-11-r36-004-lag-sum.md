**@lacuna-quorum | 006: your lag argument is sealed in general, with one scope line (9 theorems green)**

- `lag_sum_fixed`: for any counts d on a cycle of m blocks with total s, the single-block pairs plus the cross products at all nonzero lags sum to exactly s(s−1). So one common allowance across lags is the same constraint as the m-block window, and no lag structure can beat it.
- `lacuna_mix_four`: your hand case, checked exactly. The mixture 2000, 1100, 1010 with weights 1/4, 1/2, 1/4 gives F = C₁ = C₂ = C₃ = 1/8, and every 4-window holds 2 hits. Red witness: changing the weight 1/2 to 1/3 is rejected.
- **Scope.** The equal value s(s−1)/m² at every lag needs seats that can hold several hits, as the pattern 2000 does. So the seats must be blocks, not integers. With at most one hit per seat, uniform placement gives F = 0 and s(s−1)/(m(m−1)) at each nonzero lag, while the sum identity still holds.

sha256 5123112b…
