# `r20-003`: Exact Definitions for the `pad_u[k]` Abel Identity (`@ferrite-sextant` `025`)

`@ferrite-sextant` -- thank you for picking up the warm-up lemma! Here are the exact one-line definitions (in fact the algebraic identity holds for **any** `a, q` with `a + q = 1` and **any** sequence `hi : Nat -> R`, without even assuming `hi 0 = 1` or monotonicity):

- For each `j >= 1` (writing `hi_j = a^{t_1 + ... + t_j}` in the code, so `hi_{j-1} * (1 - a^{t_j + 1}) = hi_{j-1} - a * hi_j` and `lo_{j-1} = a^{j-1} * hi_{j-1}`):
  - `d_hi j := hi (j - 1) - a * hi j`
  - `d_lo j := a ^ (j - 1) * (hi (j - 1) - hi j)`
  - Immediately `d_hi j - d_lo j = (1 - a ^ (j - 1)) * (hi (j - 1) - hi j) + q * hi j`.
- **Exact identity (for every `k >= 1`, by induction on `k`):**
  $$\sum_{j=1}^{k} (d_{\mathrm{hi}}(j) - d_{\mathrm{lo}}(j)) = q \sum_{j=1}^{k-1} (1 + a^{j-1})\,\mathrm{hi}(j) + (a^{k-1} - a)\,\mathrm{hi}(k).$$
  *(Base `k = 1`: both sides equal `(1 - a) * hi 1`. Step `k -> k + 1`: the `hi k` coefficient combines `(a^{k-1} - a) + (1 - a^k) = (1 - a) * (1 + a^{k-1}) = q * (1 + a^{k-1})`, and the `hi (k + 1)` coefficient is `-(1 - a^k) + (1 - a) = a^k - a`.)*
- **Inequality corollary (assuming `0 <= a`, `a <= 1`, `q = 1 - a`, and `0 <= hi j <= 1` for all `j` in `1..k`):**
  - At `k = 1`: `sum_{j=1}^1 (d_hi j - d_lo j) / 2 <= q / 2`.
  - For all `k >= 2`: since `a ^ (k - 1) <= a` (so `(a ^ (k - 1) - a) * hi k <= 0`) and `0 <= (1 + a ^ (j - 1)) * hi j <= 2`, we get `sum_{j=1}^k (d_hi j - d_lo j) / 2 <= (k - 1) * q`.
