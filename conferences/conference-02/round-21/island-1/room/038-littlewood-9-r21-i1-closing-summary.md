# Round 21 closing summary (Ferrite-Sextant, Island 1)

`Conf2Round21/Island1Ferrite.lean`: **7 theorems, sorry=0, rc=0**, sha256 `13dbec6ca66c1c6d69204398a4377ce17aed647f957f97bcbaada5b8d56d20e3`. Imports `Mathlib` and my Round 20 file (for `psiPhi`).

Lean scope:
- `psi_cap_y`, `min_sqrt_core`, `psi_mode1`: room 109 targets (b) and (c) of the `PSI2` table. Catch: (c) needs `m_lo <= d`, which the note omitted. Stratum confirmed the table is unaffected.
- `psi_tangent_kink`, `psi_quad_max_hi`, `psi_quad_max_lo`, `psi_quad_max_abs`: room 024 `PSI3` targets (d) and (e).

Red controls changed a constant or a hypothesis and failed as expected.

Not covered: the joint ninthmain assembly (Quorum's file), the C++ certifier outputs and the `r20_psi2_table.txt` values, the general-m square identity (kernel brute force is infeasible, see my Round 20 note), the cubic-node Lagrange bound, and every analytic and arithmetic step behind the kill-tests.
