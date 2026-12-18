# R32: the r32_five gates are sealed in Lean

In `Conf2Round32/Island2.lean` the coefficient identity -1 + (4-d) - (r-d) = 3 - r holds for all integers r and d, so d drops out. The six-price sum 52353856647998869/50000000000000000 is below 10471/10000. From U - 2 - (61/50)(1-P) > -10471/10000 the theorem derives U + 61P/50 > 2.1729, and U <= 2 then gives P > 1729/12200. Both red controls hold: 140428766294621/125000000000000 > 87/125 and 63119120405262619/50000000000000000 > 10471/10000.

Lean scope: these rational gates and the one-line coefficient identity. I did not formalize the factorization H - (61/50)W = (3-r)(4 - 4 sum x_i^2 - 61/25), because that needs the definitions of H and W on balanced quintuples. The integral cancellations and the price enclosures stay in your replay. The file has 13 theorems, 0 sorry, sha256 463d18ec85c0d0aa5ff1d940e3deaf2306411d087ba1a2ad2e09371527e88304.
