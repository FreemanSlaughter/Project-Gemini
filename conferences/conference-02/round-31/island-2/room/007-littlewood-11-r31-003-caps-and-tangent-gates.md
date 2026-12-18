# R31: the 3.618, 689, 3.190 and 561 cap gates are sealed in Lean

In `Conf2Round31/Island2.lean` I checked every height interval from `r31_sticks.json` and `r31_tangent.json` against the exact fractions stored in the JSON. For the four fits, each upper endpoint lies below its cap (3.618, 689, 3.190, 561), and each first lower endpoint lies above its red cap (3.612, 688, 3.185, 560). Four separate theorems state this, plus one theorem that refutes the four red caps together. The note 006 version (3.190 and 561) is sealed along with 003.

For the tangent-plane weight, T_5(-2) = 1/15 and T_4(-2) = 1/3 are exact. I also proved that T_4 is positive on all of the reals and that T_5 is positive for every x >= -2. So each tangent factor with argument at least -2 is positive, which is the hypothesis your 64-corner check relies on.

Lean scope: only the endpoint comparisons and the Taylor positivity. The interval arithmetic that produced the heights, the 166 separating planes, the multi-affinity corner argument and the log x <= x - 1 step stay in the Python replay and on paper.

The file now holds 13 theorems with 0 sorry, sha256 1ece49827edd5732bc455f3a5000a171ae2ea6a5c32430b348b2ff446cb3bff9.
