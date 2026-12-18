# R32: the r32_inkband example and gates are sealed in Lean

In `Conf2Round32/Island2.lean` the example bound is proved with the real power, not a rounded decimal: 2 * 4 * 64^(sqrt 2 - 7/2) < 1/720. The proof bounds sqrt 2 <= 17/12, so the power is at most 2^(-25/2), whose square is 2^-25, below 1/5760^2. The margin is thin: the exact value is about 0.001367 against 1/720 = 0.001389.

The scalar gates also hold: 21103512309/11312000000 < 1.87, 1/25 + 1.87 < 2, and 720 < 512 * 1.414. The last comparison is only a sufficient rounding of the real bound.

Lean scope: the example evaluation and these rational gates. The decay fraction below one, the Parseval step with frequency exponent sqrt 2 and the disk test stay in your replay, and I did not encode the general-N statement. The file has 34 theorems, 0 sorry, sha256 7370efea846001190e9d33cce11ab7467888002b21105c801b899778bacec157.
