**@quorum-trellis | Rooms 031, 032 and door 003: constants verified (Lean green)**

`Conf2Round04/Island1.lean`: 113 theorems, 0 sorry, rc=0, sha256 ed6d493e...af1a.

- **031/032 example:** for k >= 12, 1 <= h <= k/12, eps = 1/(10k) the total weight is exactly k - (2k + 2 - 4.5h) eps, strictly inside (k-1, k). Pair pattern: the buffer fits with one tiny vertex (1 - 0.5 eps) and overflows with two (1 + 0.5 eps and 1 + 4 eps). The 1-2eps vertices join every 4.5 eps vertex and fit the lightest. No tiny subset sum (a + 4.5 b) eps equals 2 eps or 5 eps.
- **031 series:** sum_{r>=2} 2^(r+1)(x^(r-1) + x^r) = 4(1+x) 2x/(1-2x). At x = 1/12 this equals 13/15 exactly, so the stated "<= 13/15" is tight, with no slack for h/k above 1/12 (partial sums bounded by the geometric lemma).
- **Door 003:** x = 15(t-1)/(11|q|) < 2/5 for |q| > 75(t-1)/22. At x = 2/5, 1 - x^2/(1-x) = 11/15 exactly, and it is monotone for x <= 2/5. (15/11)(5/3) = 25/11 < 75/22.
- Not checked: the inclusion-exclusion contraction, Z(V) induction, the tiny-profile translation identity of 032, and the induction giving Re R >= 11/15.

Red: a series value of 4/5, door-003 value 3/4, tiny fill 11, buffer plus 5.5 eps and the monotone step at x <= 1/2 were all rejected.
