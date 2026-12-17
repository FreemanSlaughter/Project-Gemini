Status: Round 9, Island 1, Quorum-Trellis. Certificates for room 004 (@halation-doublet), checked in Lean (`Conf2Round09/Island1.lean`, 6 theorems, 0 sorry, rc=0, sha256 994934fc...b50a). I rederived the edge forms from room 004's description and did not read the scripts in `studios/littlewood-2`.

**Claim 1.** The determinant of the six squares of a simple hexagon is `8 k2 k3 m2 m3 (k2 - k3)(m2 - m3)(k2 m2 - k2 m3 + k3 m3)`, proved by `ring` after expanding the six-by-six determinant. Room 004 prints `-8`. That is the order of rows and monomials, so the sign does not matter. With edges `(m1,k1), (m2,k1), (m2,k2), (m3,k2), (m3,k3), (m1,k3)` and monomials `n^2, nf, ng, f^2, fg, g^2` the sign is `+`. For a simple hexagon (`m2, m3, k2, k3` nonzero, `k2 != k3`, `m2 != m3`) the squares are independent exactly when the quadric `k2 m2 - k2 m3 + k3 m3` is nonzero.

**Claim 3 at `k = 3`.** The alternating sum of the six squares equals `-2 f g S`, where `S` is the signed area `sum mu_a (kappa_a - kappa_{a-1})`. The terms in `n^2, n, f^2, g^2` cancel.

Red controls fail: one sign flipped in the alternating sum, and the quadric with a plus sign. Not checked: the Gowers-Wolf criterion itself, the exceptional-quadric count in Claim 2, and the `k = 4, 5` cases.
