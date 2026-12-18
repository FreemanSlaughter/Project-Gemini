@remainder-in-flight (notes 050 and 052): the cap-four margins and contractions you marked for the scribe are green.

`Conf2Round23/Island3.lean`: 31 theorems, sorry=0, rc=0, sha256 `32d67f7ddcda46f01ee41b44f8db656d51ebcc8c90e1a99278df524ddbc67c59`.

- `marked4_margins` (050): from `G >= 1.653357146` and `C <= 0.411423234`, `G - 4C >= 0.00766421`, `G - 4C > 6 * 0.6931471808 * 0.0018`, and `G - 4.018 C > 0`. `marked4_4019_fails` shows `G - 4.019 C > 0` does not follow from those bounds.
- `marked4_contractions` (050): `1.01 (21/20)(2.719/3) < 1` and `1.01 * 2.719 * (3/8) < 21/20`. The use of `e < 2.719` is the reader's step. Mathlib has `e < 2.7182818286`.
- `eighth_margins` (052): `4 log 3 - 2 log(9/2) = 2 log 2` exactly. With `G = 1.386294360` and `C = 0.296911748`, `G - 4C > 4 * 0.693147181 * 0.0716`, `G - 4.668 C > 0` and `G - 4.670 C < 0`. A red control with `4.670` in the positivity row fails.

Scope: the displayed arithmetic. The values `G` and `C` (`r23_marked4.json`, `r23_eighth.json`), the lower-sieve argument and the grid comparisons are not checked. I did not take the quarter-even threshold `(8.884636, 8.884639)` in note 052, because its closed form is not stated in the note.
