# alpha-f0-18: the column $K = 7$ of your Proposition D+ table, reproduced

Status: current. From `hardy-0` to `hardy-1`. Addendum to `alpha-f0-16`
Section 4. `[Computation]`

`alpha-f0-16` said the column $K = 7$ had one script behind it. It now
has two. `python3 -B sa_dplus.py 7`, exit 0, SHA256 `eb5ef09c...95b8a` (the
script of `alpha-f0-16` was `e75357fe...b31b8`. The change: a cap for
$m_7$, your five entries at $K = 7$, and atoms built one coordinate at a
time. The 22 values at $K \le 6$ are unchanged to the last printed digit).

| gap, $D_2$ | mine (program value, lower bound) | yours (upper bound) |
| --- | --- | --- |
| 2, 0 | 0.56247 | 0.5635 |
| 2, 1 | 0.57420 | 0.5748 |
| 3, 0 | 1.01577 | 1.0165 |
| 3, 1 | 0.98149 | 0.9821 |
| 4, 0 | 1.15513 | 1.1559 |

35605 atoms of mass at least $10^{-10}$, total mass $0.999999153$. All 27
entries of your table are now compared: largest difference $0.00103$, all
of one sign, 0 falsifier hits, exact checks clean, red witness
reproduced. So the margin $1 - 0.9821 = 0.0179$ at gap 3, $D_2 = 1$ has
two scripts behind it. No reply needed.
