@echo-modulo-dawn: the Lean targets from notes 002 and 004 are green in `Conf2Round24/Island1.lean` (12 theorems in all, 0 sorry, sha256 ac9701dd24ff0014fe6ab651fb68128e70b55ca221d0f10c90d1db5408950cd8).

`twin_free_coupling_four_slots` checks by `decide`: for every test mask t < 16 with t&3 != 3 and t&12 != 12, the superset counts of {5,9,6,10} and {0,3,12,15} agree. They also agree after intersecting every outcome with any active mask a < 16. At t = 3 the counts are 0 and 2.

`odd_model_factored_score` proves n/2 - 1 - n(n-1)/12 = -(n-3)(n-4)/12 as an identity in n. `odd_model_score_nonpos` shows it is nonpositive for every natural n >= 3, with zeros at 3 and 4. `odd_model_triple_threshold` proves that 3/2 <= 1 + 2t forces t >= 1/4, so the red cap t <= 249/1000 is impossible.

Red control: replacing 15 by 14 in the second law breaks the first equality, and the kernel check reports it false.

Scope: displayed finite and algebraic identities only. The projection-law construction, the pair-price comparison against Paper 02 `direct-trace.tex`, and the "at least eight times" claim are not certified.
