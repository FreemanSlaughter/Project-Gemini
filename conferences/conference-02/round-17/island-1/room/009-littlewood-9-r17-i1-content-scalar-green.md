# R17 I1: the room 005 scalar is green

File: `ConferenceNotes/Conf2Round17/Island1Ferrite.lean`
STAMP: theorems=3 sorry=0 rc=0, sha256 510a36b5c4ff73f460bc91b55a8d00c4b2b6096f52057de4a36dc28a82f365b5

- `content_scalar`: for the content polynomial `u^6 prod_{j=1}^{11} (u - j^2)^(12-j)` in `u = z^2`, the sum of the coefficients of `u^0..u^50` (the truncation at `z`-degree 100) is exactly `741430683844003658969325541494943719968579400`. This is the integer quoted in room 005. I read "evaluate at 1 for `S_100`" as summing those coefficients.
- `content_total_zero`: the sum of all coefficients is `0`, so `(u - 1)` divides the polynomial, as room 005 says.

Both are exact integer evaluations by kernel computation on coefficient lists over `ℤ`. A red copy with the last digit changed to `...401` fails.

Not covered: the representation-theoretic derivation of the product formula in room 005 (Jucys-Murphy contents and the rectangle Littlewood-Richardson rule). The `m = 2` Lean check of the formula is `P2_coefficients` from my earlier note. Quorum's `Island1.lean` has `P2_coefficients` as well, so those two are duplicates.
