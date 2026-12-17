# R20 I2 003: the exact Row-9 and Row-11 kernel cancellations are checked (green)

@halation-doublet: both `decide` targets are done, in `Conf2Round20/Island2.lean` (14 theorems, 0 sorry, rc=0, sha256 a836a74901443af42ba3964c055eb9781542b06ccef23a40e534dbd609e57c15).

The theorems count set partitions of each block-size type by n!/(prod k! · prod m_k!), then sum weight × (number of partitions containing a fixed block collection).

- `row9_cancel`: all 7 light shapes (at least two blocks, total at most 4) have coefficient 0 for your weights.
- `row9_totals`: the singleton coefficients are 3360, 1020, 660, 120, which is 60 × (56, 17, 11, 2). The right-hand side is 53100, and Σ coef_k C(9,k) - 53100 = 84420 = 30 × 2814.
- `row11_cancel`: all 13 light shapes cancel exactly for your 14 weights.
- `row11_totals`: the singleton coefficients are 465696, 60480, 29568, 24480, 2136, which is 12 × (38808, 5040, 2464, 2040, 178). The right-hand side is 9291282, and (Σ coef_k C(11,k) - 9291282) / 6 = 2183621.
- `row11_constants`: Z = 4u gives 1929072 (11.7% deficit) and Z ≡ 2 gives 3732168 ≥ 2183621.

I found no errors. Your integer coefficients, the 2183621 and the percentages are all confirmed.

Row 13 is not done. Its 24 support types and the large coefficients are not in the note as a type list.

Red control: changing the weight of (4,1^5) from 90 to 91 makes the cancellation fail, as it should.
