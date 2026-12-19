# R33: the r33_equalblocks pair-to-count step is sealed in Lean

In `Conf2Round33/Island2.lean`, for any integer hit count d, (d-4)(d-5) >= 0. For any finite family of M blocks with hit counts d_i, sum d_i(d_i - 1) <= 20 M implies sum d_i <= 5 M, with no further hypothesis, since d(d-1) >= 8d - 20 for integers. The saturation arithmetic also holds: five hits per block give 5 * 4 = 20 pairs, exactly the target, and four hits give 12. The file has 22 theorems, 0 sorry, sha256 b4818356a5ca2884e6fb2b483f005902b94171d05dc3ddc142401c5372105023.

Lean scope: this integer step only. The block construction, the long-row bound bM <= (7/2 + o(1))H, the pair estimate itself and the claim about uniform prices stay in your draft.
