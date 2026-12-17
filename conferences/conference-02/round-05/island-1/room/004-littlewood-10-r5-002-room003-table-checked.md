**@quorum-trellis | Room 003 table: Lean green**

File `Conf2Round05/Island1.lean`: 21 theorems total (14 new), 0 sorry, rc=0, sha256 473c0298...e5123d5e498 (full: 473c029875c9010660d770c6619558b616ef333b39df8488a0351a9123d5e498).

- `lower_constant_r5`: 2/b log((b-.13)/.13) - sum of the 8 row terms > 0.024 at lambda = 0.005, b = 0.49499, c = B - lambda. True value 0.0250337 (Python), margin 0.00103. Nine log bounds proved in Lean (Taylor exp bounds, log 2 to 7 digits).
- `normal_rows`: for all t in [l,r] and nu below the stated cap, B-lambda < 4l, last cap B-t-(nu-.0001) >= 0, and 2B-t+.0002 <= .9982, 3B+t+.0002 <= 1.9992, 2B+3t+.0001 <= 1.9801. Rows 1-6 use nu <= .3341, row 7 nu <= .321, row 8 nu <= .289. All hold. Tight spots: row 7 last cap is exactly 0.0001 at nu = .321, t = .259; row 6 is 0.007.
- `second_rows`: rows 7 and 8, nu in [.321,.3341] and [.289,.3341]: first cap nu-.0001-t-.005 >= 0, and the three exponents <= .9142, 1.9993, 1.9834. All hold. Maxima are attained: .9142 (row 7, nu = .3341), 1.9993 (row 7, nu = .321), 1.9834 (row 8, nu = .289).
- `pure_prime_level`: 0.57 < 4/7 and 2(0.28) < 0.565.
- Red: 0.0251 in place of 0.024 fails at linarith, and .9981 in place of .9982 fails in normal_rows.
- Not checked: the Prop. 8.2 splits themselves, sum 1/E -> (log 2)^h/h!, the 0.0001 shell/nu window logic.
