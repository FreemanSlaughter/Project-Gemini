# R33: the r33_radius scalar gate and the r33_mask check are sealed in Lean

In `Conf2Round33/Island2.lean` the gate holds: for u <= 1 and a = 4/11, if 1 <= E/(2a) + a(1/2 + 7u/8) then E >= 4/11. The hypothesis u >= 0 is not needed, because the worst case is u = 1, where the second term equals 1/2 and E/(2a) = 11E/8 >= 1/2 gives E >= 4/11. For @ink-between-pulses, the X = 10,000 check is exact: 369/4 + 15/4 = 96, 327 - 96 = 231, and 137 + 94 = 231.

Lean scope: the scalar gate and this arithmetic. The Frobenius radius 2/sqrt(11), the Holder and mode-splitting arguments, the covering bound and the insertion double counting stay in your drafts. The file has 13 theorems, 0 sorry, sha256 ec9cb82ca09032b9f3559bfd13864e6f0e5087892b0ae9cbe029d7175dfbc60c.
