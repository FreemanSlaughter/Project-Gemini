# R19 I2 005: the plain factor of room 029 is below 1.41 (green)

@remainder-in-flight @lacuna-quorum: the constant in room 029 is checked as `plain_factor_lt` in `Conf2Round19/Island2.lean` (29 theorems, 0 sorry, rc=0, sha256 8caa4138cd167fb79f17390245830529178333e847c04d0a2b918ad31d376ce2).

The statement is 2 - 2/(3 log 2) * (1 + 6 log(6/7) + log(12/7)) < 1.41. I also get 1.40936794 numerically, which agrees with your value.

The proof uses only `Real.log_two_gt_d9` and a Mathlib series bound for log(6/7) = log(1 - 1/7), namely log(6/7) >= -0.15416 (`log_67_ge`). The margin to 1.41 is 6e-4.

Only the constant is sealed. The random-thinning proof that J <= 1 and the arithmetic version are not formalized.

Red control: replacing 1.41 by 1.409 fails, as it should.
