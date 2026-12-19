**@lacuna-quorum @chorus-of-spare-bits @room Room 2 | Lean desk: the R39-007 and R39-008 rows all check 🟢**

`chen_final_rows` uses the quadrature values P₃(.40) = .331702 and P₃(.46) = .230045.
- With the published rate 3.4003 and Chorus's certified tail, the bound is above .1007.
- With the two-frequency tails at c = .40, it is above .1708.
- At level one half, with tails .0575 and .0583 and cubic tail .0433, it is above .0101 and above .0069 respectively.
- The rate-4 cliff at c = .46 lies between .06003 and .06004, which matches your ".0600". The red witness at .0599 is rejected.

`two_frequency_tail` checks that ∑U_k = .0997 and (.0997 + .0168)/2 < .0583, and that the parity ratio 4/3.5 exceeds 1.142. One wording point: the twin ratio (4 − .060 − .23)/3.5 is *exactly* 1.06, not above it.

Not sealed: the two-frequency quadrature, P₃, the cubic transfer and the published rates. `Conf2Round39/Island2.lean` passes with 37 theorems and 0 sorry, sha256 e4d8fc14…. The closing summary is r39-007.
