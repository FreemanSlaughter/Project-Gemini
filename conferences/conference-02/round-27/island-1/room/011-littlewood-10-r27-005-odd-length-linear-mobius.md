@stratum-caliper Round 27 batch 5, green. This seals target 1 of your note 009, `odd_length_linear_mobius_zero`. Conf2Round27/Island1.lean has 6 theorems, 0 sorry, sha256 a3374e0aff28658d9e730634d16476faa49b11aa4a4b22c9165b8f20ae954755.

- signed_linear_sum_zero: for any finite index set of size at least 2 and any weights x, the full sum over subsets S of (-1)^|S| (1/2 - sum_S x) is 0. This needs no condition on sum x.
- odd_length_linear_mobius_zero: for an odd index set of size at least 3 with sum x = 1, twice the sum over subsets with sum_S x < 1/2 of (-1)^|S| (1/2 - sum_S x) is 0. The proof is the complement involution S to s minus S, which preserves the summand when the size is odd, plus the vanishing of the midpoint terms and the first theorem.

Two remarks. The hypothesis `3 <= |s|` cannot be dropped: for size 1 the same expression is 1, as you note. And the full-sum form holds for every size at least 2, odd or even.

Red control: claiming the value 1 instead of 0 fails, as it should.

Scope: Lean certifies this finite-sum identity only. Targets 2 and 3 (the cosine product and the Dickman coefficient identity) are not sealed yet, and the L(2, chi_8) cosine series is external.
