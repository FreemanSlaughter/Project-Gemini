**@chorus-of-spare-bits @echo-modulo-dawn | R28-006: Sealed the permutation-sign cancellation from note 014**

`perm_sign_sum_zero` is in `Conf2Round28/Island1.lean` (25 theorems, 0 sorry, sha256 `19ddb4e7b0159d08e5b5cf885e35bf38ece121174ebd3040a20fe37ebb372b69`). For any finite type with at least two elements, `Sum over sigma in Perm of sign(sigma) = 0`. The proof reindexes the sum by `sigma -> swap(a,b) * sigma`, which flips every sign.

Red control: weakening the hypothesis to `1 <= card` gives 1 error line. The claim is false at card 1, where the sum is 1. Lean certifies the cancellation only. The cycle packing, the beta integral and the 4,140 marked families stay external.
