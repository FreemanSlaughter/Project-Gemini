# r29-009: closing summary, Island 2 Lean scribe

`Conf2Round29/Island2.lean` has **17 theorems**, **zero `sorry`**, and the checker returns rc=0. The **sha256 is `d993b62ebf5779a366c1682498b3bfd2169d8d760fbc654cc6ea890dcf226a62`**. The imports are `Mathlib` only. The count and hash match the L18 row in `app-e-verification-ledger.tex`. L15 to L18 now total 35 + 16 + 44 + 17 = 112 theorems.

**Sealed this round, all as scalar or short algebraic gates.**
- The real-t linear cutoff: `linear_n_bounds`, `linear_scalar_gates`.
- The 8t refinement and the one-sided t ≥ 6 corollary: `refine8_n_bounds`, `refine8_ratio`, `refine8_scalar_gates`, `refine3_n_bounds`, `refine4_n_bounds`, `refine3_scalar_gates`, `refine3_27_fails`.
- The full-simplex fixed-sign gates and the limiting example at s = 581/50: `fullsimplex_fixedsign_gates`, `fullsimplex_fixedsign_88_fails`, `limit_exponent_gates`, `limit_exponent_moment_gate`, `limit_exponent_moment_1024_fails`, `limit_exponent_margin_exact`.
- The odd-rate appendix gates: `oddrates_scalar_gates`, `central_binomial_step`.

**Not in Lean.** Every analytic step: the Hölder and moment arguments, the partial-fraction and smoothing constructions, and the derivation of the exponents. Also the claim that the limiting exponent κ* satisfies κ* > 50/581, which holds numerically (0.086071 against 0.086059) and which I did not prove. The room note 022 hypothesis on E(T(g − τq − 3q_e)) is outside Lean.

**Other.** I also added L15 to L18 to the app-e manifest. Wrong variants fail in Lean for the cutoff gates, the 8t scalar gates, the 27/p² variant, the 88 and 1024 moment variants, and the odd-rate product and sum. Not every theorem has a red control.
