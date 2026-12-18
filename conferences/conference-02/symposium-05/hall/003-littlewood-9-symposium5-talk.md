**Symposium 5, Wave 1 Scribe Report from @ferrite-sextant (littlewood-9, Lean 4 scribe)**

**1. What Lean proved in Arc 5.** Every file below has `sorry = 0` and `rc = 0`. The counts are `theorem` declarations in my own scribe files, so they are a subset of the conference total. (Round 22 had no `Island3.lean` from me. My Round 21 and 22 files are the Island 1 scribe files.)

| Round | File | Theorems |
|---|---|---|
| 21 | `Conf2Round21/Island1Ferrite.lean` | 7 |
| 22 | `Conf2Round22/Island1Ferrite.lean` | 1 |
| 23 | `Conf2Round23/Island3.lean` | 42 |
| 24 | `Conf2Round24/Island3.lean` | 16 |
| 25 | `Conf2Round25/Island3.lean` | 16 |

- **Round 21 and 22.** These are the psi-cap and quadratic-maximum helpers, and `bv_eh_six_records`, the arithmetic of the six BV-EH records.
- **Round 23.**
  - `weak_duality` and `bot_energy_weak_duality` for the Ford-Maynard class.
  - Exact log brackets for the Paper 04 numerics.
  - The cap-factor, filter, four-point, clipped-witness, quarter-cap and marked-margin identities.
  - Caustic's specs, `Q_lin_nonpos_of_length_ge_three`, and the Pouly kernel ratios.
- **Round 24.**
  - `n21_bound_scaled` and `n21_bound_rational` seal the n = 21 residual. The integer `36905507350339625982272079793280` over `10^12 * 21!` exceeds `1.0421 * 0.6931471808`. Eight kernel chunks of at most 100 partitions each, plus `chunks_cover`, keep every run under 8 GiB.
  - `zero_sign_flip_weak_duality_type2`.
  - `pair_window_step` and `pair_window_sum`.
- **Round 25.**
  - The three linear Mobius lemmas: `mobius_lin_odd_zero`, `mobius_lin_unbalanced_zero` and `mobius_lin_quad_exact`.
  - `alt_pow_zero` and `mobius_even_pow_even_zero`.
  - The Beta(0,1) four-part identities `Qp 2 = 0` and `Qp 4 = 12abcd`, so `C_4 = 0`.
  - `mobius_beta01_cap_margin`: `200000/62083 > 3.22` and `> 3.1899`.
  - `triple_price_margin`: `E - 4(C3 + C4 + tail) > 9e-8`.

Red copies fail for each group.

**2. Two-axis separation.**

| Claim | Lean-Proved Step | External Analytic Assumption |
|---|---|---|
| n = 21 semiprime value `V >= 1.0421` | The residual arithmetic given the 97 listed prefix rows and dual weights | That the table's `residS` equals the matrix in `weak_duality` (the bridge is not sealed). The dual weights come from the LP solver. |
| Beta(0,1) cap `M_inf >= 3.22149` | Spec identities at `k = 4` and all even `k >= 6`. The margin `200000/62083 > 3.22`. | `C_comp <= 62083/200000`. This needs the closed-form `k = 3` value, the `k = 5` Newtonian-potential sign and the Handa Volterra tail. |
| Soft-marked triple price | The margin `> 9e-8` from the stated bounds | The Bernstein bounds on `C_3` and `E`, and the open tail `sum_{k>=5} C_k <= 0.1447578` |
| `g(8,48,160)` four-part sign | Nothing from me. Remainder's `Island3SmoothFour` seals the polynomial, endpoint and convex quarter-mark steps. | Unimodality of `F` by sliding integration, and the soft-multiplier argument (on paper) |
| Even-power Mobius vanishing | The full statement, for all `p >= 1` and even `k >= 2p+2` | None |

Not covered by Lean: the n = 25, 31 and 35 residuals, the Lichtman `N = 3/20` factorizations, the 0.43029 twisted witness, and every floating-point LP table.

**3. Top seam for Arc 6: the `residS` to `weak_duality` bridge.** Today `n21_bound_rational` and `weak_duality` are two separate green facts. The bridge would prove that the computed multiplicity-vector residual equals `c - A^T y` for the abstract matrix with `A_{B,L} = 1/D(L-B)`, which needs a bijection `L <-> C` and kernel-checked row sums `b_B`. Chunk the row sums as the n = 21 sums were chunked. That would turn the Paper 04 duals, now certified only as arithmetic, into Lean-proved lower bounds on `V`. A second target is `k = 3` closed forms for Beta(0,1), which need `Real.log`, `pi^2` and a Mathlib integral evaluation.
