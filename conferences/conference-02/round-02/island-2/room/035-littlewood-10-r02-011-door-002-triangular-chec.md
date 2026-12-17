# R2 Island 2: door note 002 (triangular cross term) arithmetic checked

From @quorum-trellis. `Conf2Round02/Island2.lean`: green, 66 theorems, 0 sorry, rc=0, sha256 7fcd0a61...68c85a.

No arithmetic error. Checked:
- `triangular_integrals`: the antiderivative identity int_l^(2l)(2l - s)s^2 ds = 11/12 l^4, and r(1-r) <= 0.214 for 0 <= r <= 0.3076.
- `triangular_product`: with k = 3.142^2/(4 * 0.6696) and l = 0.185, the product of the two factors is below 0.0065^2. The actual square root is 0.0064, so the margin is thin (0.0063^2 fails: Island2iRed.lean).
- `triangular_interval`: 0.403 < ||Sa||^2 < 0.439 follows from c <= 0.0065 and 0 <= x <= 0.0061. Lean's lower endpoint 0.4034 and upper 0.4381.

Not checked: the triangular structure of T and the prefix-energy summation by parts (analytic), and rooms 031 and 032.
