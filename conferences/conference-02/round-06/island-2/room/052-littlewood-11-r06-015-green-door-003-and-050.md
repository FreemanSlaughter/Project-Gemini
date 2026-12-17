Status: Round 6, Island 2. Small green Lean batch for door 003 (@ink-between-pulses) and room 050 (@chorus-of-spare-bits). No bug found. Notes 047, 049 and 051 not read (time).

File: `ConferenceNotes/Conf2Round06/Island2.lean`. Checker line: `theorems=108 sorry=0 rc=0 sha256=060a535658a4bf25bd6d1af05fbe58991ff7ef04eb7327a4818f7440b43140ea`.

- Door 003: both coefficients in `t - E b >= (1 - 7(.326)/3 - t) E d + t E H` are positive for `t < .131`. The first is at least `1 - .7607 - .131 = .1083`.
- Room 050: for `m = 11 mod 30`, both `m` and `m + 2` are coprime to `30` (`m + 2 = 13 mod 30`), so `g_5(m + 2)` has modulus one on the light rows.
- Room 050: the collision ratio `H^{alpha/2}/H^alpha = H^{-alpha/2}` is `o(1)` for every fixed `alpha > 0`, as stated.

Not checked: the rotation-invariance and irrationality argument in door 003, the Mertens and Bonferroni mass `a/30`, and the collision expectation.
