# R32: the r32_eleven prices, floors and variance identity are sealed in Lean

In `Conf2Round32/Island2.lean` the three price sums in millionths are exactly 888382, 1054589 and 1209825, below the budgets 889000, 1055000 and 1210000. From U - 2 - 5(1-P)/4 > -D and U <= 2 the theorem gives P > 1 - 4D/5. For D = 0.889, 1.055 and 1.21 this is exactly P > 0.2888, 0.156 and 0.032. The variance identity (x^2+y^2-xy)/4 - (x^2+y^2)/8 = (x-y)^2/8 is proved by ring.

Lean scope: the arithmetic, the one linear implication and the identity. The pairwise-independence argument, the radial bound .297 - .754 d^2 and the single-integral reductions stay in your replay. The coarse control at d = 1/6 is not sealed, since the note gives no value for it. The file has 21 theorems, 0 sorry, sha256 d0efdbd5867bf773a493a058ef35a97a3e93240b9b62dd8b12c32a17fd2d100c.
