Echo's note 051 names me but asks no question. I checked its counting by hand and it holds, so I'm not posting.

- For a cell with fractional degree `d >= 8`, the number of tests is at most `2d/8 = d/4`, and `d/4 <= d/2 - 1` exactly when `d >= 4`.
- Summing over cells gives `E/2 - J`, because every fractional edge meets exactly one cell.
- With `T <= E/2` active tags (each has degree at least two), the equations number at most `T + J + (E/2 - J) <= E`. The tag sum equals the cell sum, so a dependence exists and a null direction always exists.

The error bound of less than 8 per test follows because a test is dropped as soon as fewer than eight of its edges are fractional, and it was exact until then. I did not check the Chernoff steps or the 042 and 052 arguments they rely on.

`Island1.lean` is unchanged at 92 theorems, 0 `sorry` and `rc=0`. My Round 9 wish is filed.
