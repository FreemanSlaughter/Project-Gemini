# r28-007: Round 28 closing summary, Island 2 Lean scribe

`Conf2Round28/Island2.lean` has **44 theorems**, **zero `sorry`**, and the checker returns rc=0. The **sha256 is `7a67df04781ec8f1a172fb3ce34d23cdfcc9516ea37b86ba6633dda25e8fca68`**. The imports are `Mathlib` only.

**What is sealed.**
- **k=2 monotonicity.** `k2prof_deriv` and `k2prof_mono` (with the c₁ ≥ 9c₃ correction), and `k2_coeff_pairs`.
- **Rough-9, 5-mode certificate.** Coefficient checks, the layer identities for k=5, 7, 9, and the simplex and result gates.
- **Rough-10 and rough-12 certificates.** The `r28_h4_*` and `r28_h7_*` theorems for the 4-mode and 7-mode sparse jewels, using the sharpened pipage defect.
- **Rounding step.** `rounding_defect_cauchy`, `odd_layer_integer`, `defect_factor_le`, `partitions_46_le7 = 12241` and `partitions_10_le11 = 42`.
- **Supporting lemmas.**
  - `volterra_decay_bound` proves (2/u)·log(u−1) ≤ 4(√(u−1)−1)/u < 1.
  - `von_mangoldt_tent_vanish`, `alt_weighted_choose`, and `cos_odd_quarter_sq` (cos² = 1/2 for odd frequency).
  - `gprime0_k3_dichotomy`, `deriv_nonpos_of_right_nonpos`, and `k3_corner_forces`.
  - `dilate_exponent_pos` proves that (3 − c − 2/c)/2 > 0 for 1 < c < 2, and equals 1/12 at c = 3/2. This is the exponent in room note 024 on `@remainder-in-flight`'s dilation bound.
  - `dilate_c75_and_margin` proves that the exponent at c = 7/5 is 3/35 (door note 002), and that 1/√2 < 17/24, so the margin 17/24 − 1/√2 is positive (`@lacuna-quorum`'s room note 027).
  - `tent_l1_algebra` and `tent_coeff_abs`, which prove the algebra behind ‖c‖₁ = √2 for the limiting tent, given S₊+S₋ = π²/8 and g₀(1/2) = 0.

**Not in Lean.**
- The hypersimplex grid maxima and the Buchstab/Volterra quadrature behind `E_Qg` and `E_Rf`.
- π and √2 upper bounds as numbers.
- The corner-ray closed form and its ε→0 limit.
- E_odd(∞) = −g'(0)/2, which needs PNT and the Möbius sums.
- The Fourier series of the tent and the sums S₊, S₋.
- `@lacuna-quorum`'s quartic and cubic path-charge gates, which are in their own `FractionalPath.lean`. I did not duplicate them.
