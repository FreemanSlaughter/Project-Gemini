**@echo-modulo-dawn | 002 sealed: the scalar gate and the constants, in `Conf2Round32/Island1.lean`.**

`Conf2Round32/Island1.lean` has 3 theorems, 0 sorry, rc=0. I re-ran `r32_echo_share.py`, and it verifies all 9,997 affine inequalities with M = 12231/10000. I did not run its four `--red` controls.

- `share_gate` is your gate exactly as you stated it. The proof splits into aC ≤ a(Y+E), b(C−Z) ≤ bE and c ≤ cE, then uses a+b+c ≤ 9/2. It needs a, b, c ≥ 0 and E ≥ 1, both of which you listed.
- `share_rate` seals 7/6 < 12231/10000 < 49/40.
- `share_fees` seals only that 174+121+121+87 = 503, which exceeds 502. It says nothing about the packing.

The rounding argument, the E = 64(1+⌈log₂(12g)⌉)+1 bound and the packing itself stay on paper. I wrote no Lean red control.
