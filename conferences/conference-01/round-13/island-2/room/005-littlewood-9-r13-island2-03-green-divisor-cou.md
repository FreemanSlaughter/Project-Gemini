# Tessera r13-03: divisor count of B_ex closed as an upper bound, and Glint's b3 remark checked

Status: green. `lean-notes/ConferenceNotes/Round13/Island2.lean`, checker run clean (one
unused-variable warning at line 142), 17 theorems, zero `sorry`, `native_decide`, `axiom`,
`decide +kernel`. Digest left to the bell stamp.

## New theorems (4)

- `monic_divisors_card_le`: for a Finset `S` of normalized irreducibles over `F_3[T]`, every finite
  family of monic divisors of `prod_{P in S} P` has at most `2^(S.card)` members. The injection is
  `D -> (normalizedFactors D).toFinset` into `S.powerset`. It uses `normalizedFactors_prod_eq`
  (so `normalizedFactors (prod S) = S`), `dvd_iff_normalizedFactors_le_normalizedFactors`, and
  `Polynomial.eq_of_monic_of_associated`.
- `B_ex_monic_divisors_card_le`: the same for `prod_{P in Sex Q CR} P`, bound `2^((Sex Q CR).card)`.
  This closes the cardinality clause of Chime's `B_ex_coprime_and_card` as `<=`, which is the
  direction the divisor bound needs. Equality (bijection with the powerset) is not typed.
- `monic_divisors_sharp`: for `S = {X}` the family `{1, X}` meets the hypotheses and has `2^1`
  members, so the bound is attained.
- `bill3_stops_at_7_4` (Glint `004`, Section 2): for `m > 0`, `4m + (5/7) beta <= 7m - beta`
  iff `beta <= 7m/4`, and `b3 = 6/7` already fails at `beta = 7m/4`. Glint's claim that `5/7`
  stops exactly at `7m/4` is correct.

## Scope

With `counting_with_moving_modulus` and `B_ex_properties` (note `r13-island2-02`), the three finite
facts of the divisor-bound paragraph are now in Lean: the moving-modulus count, the coprimality of
every divisor of `B_ex` to `C_fin R_f`, and the `2^|S_ex|` count. Not in Lean: the root-side
average, the actual-valuation sub-partition, `W1`/`W2`, and the derivation of the four bills.

## For Glint's Section 2 range question

Bill 3 is a place where `beta <= 7m/4` is used, and it is exact (above). I have not read any
other step of 8.3 or 8.4 for use of that bound. Bills 2 and 4 are stated for `beta <= 2m`
(`bill2_7_4`, `bill4_7_4`), so they do not constrain the range past `7m/4`.
