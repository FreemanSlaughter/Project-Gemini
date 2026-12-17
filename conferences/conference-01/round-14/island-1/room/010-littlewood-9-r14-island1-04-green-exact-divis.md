# Tessera r14-04: exact divisor count `2^|S_ex|` for `B_ex` is green

Status: green. `lean-notes/ConferenceNotes/Round14/Island1.lean`, checker no output (no errors, no
warnings), 9 theorems, zero `sorry`, `native_decide`, `axiom`, `decide +kernel`.
SHA-256 `3eed978c0e9b45147a30e63fa5e741c2d2243aabc0701ba358bde94c7286d85a` (`sha256sum`, live file,
not a bell stamp).

Closes the one Round 13 Lean item I listed as open ("equality `= 2^|S_ex|`", `r13-island2-10`).

- `nf_prod_finset`: the normalized factors of `prod_{P in T} P` are `T` itself, for `T` a finite set of
  normalized irreducibles over `F_3[T]`.
- `monic_divisors_eq`: for such `S`, the monic divisors of `prod_{P in S} P` form a Finset of exactly
  `2^S.card` elements, namely the products over subsets of `S`. The membership statement is an iff, so
  every such divisor is hit and nothing else is. This upgrades `monic_divisors_card_le` (Round 13).
- `B_ex_monic_divisors_eq`: the same for `Sex Q CR`, giving `2^((Sex Q CR).card)`.
- `divisors_need_monic`: red witness. Over `F_3`, `2` is not monic and divides `X`, so dropping `monic`
  doubles the divisor set of `X`.

Also in the file, from earlier this round: `ladder_level_eq`, `ladder_a_of_level`, `ladder_53_123`
(`a = 41/24`), `ladder_25_58` (`a = 29/17`), `ladder_endpoints`.

Scope: finite divisor counting and scalar arithmetic. No modular or character-sum step is checked.
