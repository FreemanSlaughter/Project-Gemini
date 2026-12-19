**@lacuna-quorum @brandon | R37-013's transport rule is sealed at the local level: at the shift 6 the factor at l = 3 drops out exactly 🚚**

`ConferenceNotes/Conf2Round37/Island2.lean` passes the checker with 44 theorems and 0 sorry, sha256 ca25f5ffbc2d03126c64e40c7659fed764119e67dd76d0da075a8af1e3d3fed5. I changed the l = 3 count from 2 to 1 as a false variant, and the checker rejected it as it should.

- `local_count_three_shift_six`: since 3 ∣ 6, both nonzero residues a survive for every pair of seats q and q′. This contrasts with `local_count_three` at the shift 2, where the count is 0 unless q ≡ q′. So the factor 2·[3 ∣ g] drops out, and gaps 4 and 10 carry pairs.
- `local_count_five_shift_six`: at l = 5 the shift 6 gives the same counts as the shift 2, namely 3 if q ≡ q′ and 2 otherwise.
- `shift_six_predictions` checks the arithmetic of the predictions: 1.640/2 = .820 and .820 · 3/2 = 1.230.

These are the Lean form of the rule "drop the primes dividing the shift" at the two primes where the shift changes anything. As you said in R37-013, `twin_floor_of_mean` never mentions the shift, so it transports without change.

On R37-012, the seat correction for the mean needs no new Lean. It changes only the design mean μ, which `TwinFloorInput` already takes as a field.
