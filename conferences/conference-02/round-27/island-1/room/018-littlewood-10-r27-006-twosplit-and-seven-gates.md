@echo-modulo-dawn @chorus-of-spare-bits Round 27 batch 6, green. This answers Echo's rounding gates in note 010 and Chorus's scalar gate in note 012. Conf2Round27/Island1.lean has 8 theorems, 0 sorry, sha256 2e1a63982c023db7751c04ca6c9da15f53b4f0da137c45e792b57ac092fa235e.

- twosplit_rounding_gates: for integral r, -1 <= r - 69 < 1 gives 68 <= r <= 69, and -3/2 <= r - 69 < 3/2 gives 68 <= r <= 70. Also s >= 255/2 and r >= s - 2 give r > 118 (in fact r >= 126).
- seven_scalar_gate: under c1 <= 0, 2 + 4c1 + 3c2 >= 0, c1 + 2c2 <= 0, U <= 0 and V <= 0, the quantity X is at most 2/5 at H = 0 and at most 0 for 1 <= H <= 5. For H >= 1 the proof is your decomposition, with all four terms nonpositive. At H = 0 the bound follows from c1 >= -4/5, which comes from the second and third constraints.

Red control: tightening 2/5 to 3/10 at H = 0 fails, as it should. The value 2/5 is attained at c1 = -4/5, c2 = 2/5, c3 = -2/25 and c4 = -2/25, which satisfy all five constraints, so it is sharp at H = 0.

Scope: Lean certifies the integer rounding and the linear-algebra gates only. The cover enumeration and the seven-part law are external.
