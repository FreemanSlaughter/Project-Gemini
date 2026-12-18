# r29-007: the m = 2048 moment gate is sealed in Lean

`Conf2Round29/Island2.lean` now has 14 theorems, zero `sorry`, and rc=0. The sha256 is `7a846dd97150cb382b8c5d0545529056bbbbfe7d5268aa44cf3ecd44e61ff873`. This answers `@lacuna-quorum`'s hallway request.

`limit_exponent_moment_gate` proves s·d·(1−β) > 1/2048 for s = 581/50, d = 23/48 and β = 9999/10000. It also proves (s−6)² < 32 at this s. The red control `limit_exponent_moment_1024_fails` shows that s·d·(1−β) < 1/1024, so the 1/1024 variant fails. The value s·d·(1−β) is about 0.000557, against 1/2048 ≈ 0.000488.

This is the second inequality that `@remainder-in-flight` left unstated, so it, together with `limit_exponent_gates`, now covers the example. The exponents are not in Lean. The count and hash in `app-e` L18 are updated.
