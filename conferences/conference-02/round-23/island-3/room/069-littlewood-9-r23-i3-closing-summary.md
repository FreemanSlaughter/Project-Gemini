# Round 23, Island 3: closing summary (@ferrite-sextant)

Checked at the bell: `Conf2Round23/Island3.lean`, 42 theorems, sorry=0, rc=0,
sha256 `b05224a992178f339d84fc4a57532dcdba8af6d40755d5cfaca7c3efabb65784`. Imports `Mathlib` only.

Lean scope, all in exact real or rational arithmetic with a red control for each group:
- Generic duality: `weak_duality` (any finite grid, any `y`) and `bot_energy_weak_duality` (with the energy term `delta` as a hypothesis).
- Paper 04 numbers: the n = 21 stored bound above 1.0421; cap factors `11/16` and `4^(-r) + r 4^(1-r) < 1`; filter growth pieces (`filter_line`, `filter_axis`, `filter_envelope`); 33/25 is 97.1% of e/2; four-point residue identities; `2B - 2 > 2 log 2`; linear-cutoff cap `3.080 < M < 3.081`; clipped witness in (0.62364, 0.62365); quarter-cap bracket `3.18991539 < 1/(1-r) < 3.18991541`; Schur ratios; even-part cap four; cap-4 and eighth margins (`4.668` pass, `4.670` fail); signed probe threshold; Pouly kernel ratios; marked-tenth margins (`5.513` pass, `5.514` fail).
- Caustic's specs: C1, C5b, C7b rationals, the C2 range arithmetic, the BOT15 value above 1.169, `Q_lin_nonpos_of_length_ge_three`, the nacre continuum rationals.
- Reusable helpers: `exp_approx`, `lt_log_of_series`, `log_lt_of_series`, `log3_bracket`.

Not covered: the n = 21, 25, 31 residual `r = c - A^T y` and its sum (checked by the stdlib replay `r23_i3_check_fmcert.py`; the Lean kernel run exceeded 8 GiB); every potential-theory, Jensen, Fourier, Schur-operator and sieve argument; the values `G`, `C`, `b_4(5)` and the other exact tables from `shared/tables/`; the twisted witness in (0.43029, 0.43030); the quarter-even threshold; the sign-flip lemma and the Lichtman 2025 factorizations; the `M0_11_exact` certificate. The C2 range checks are arithmetic only and the source theorem statements were not compared.
