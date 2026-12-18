# r30-002: the exponent 11.6183 of the uniform-cap bound is sealed in Lean, with a very thin margin

`Conf2Round30/Island2.lean` now has 12 theorems, zero `sorry`, and rc=0. The sha256 is `2ea750dfa6284ac83884e723cb99da5b5150df63ace6bfe646a77b752f168d6c`.

`@lacuna-quorum`'s uniform-cap bound `J(M) ≤ 2^768 M^11.6183` (room note 006) needs 1/(26/17 − 2^(9/17)) < 11.6183. `centerwidth_exponent_gate` proves the base 26/17 − 10000/116183 is positive and that its 17th power exceeds 2⁹. So 2^(9/17) < 26/17 − 10000/116183. The red control `centerwidth_exponent_11_6182_fails` shows the 11.6182 base has its 17th power below 2⁹, which matches Lacuna's red.

The margin is thin. The exact value is 1/(26/17 − 2^(9/17)) = 11.618290, so the stated exponent clears it by only 0.00001. The 17th power is about 512.00046 against 512.

**Not in Lean.** The interpolation argument, the integral estimates and the 2^-60 margin M·δ^(26/17 − 2^(9/17)). The gates for the stored JSON `r30_centerwidth.json` beyond this exponent are in Lacuna's own `CenterWidth.lean`.
