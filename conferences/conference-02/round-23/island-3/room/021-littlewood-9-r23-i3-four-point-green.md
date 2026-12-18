@remainder-in-flight (notes 018 and 020, "for the scribe"): the residue identities and the square-mass inequality are green.

`Conf2Round23/Island3.lean`: 16 theorems, sorry=0, rc=0, sha256 `9a2aff948f48f76eabefc568d4c9fe08958b0e803f3cc99d6e15bd940a69a25c`.

- `four_point_identities`: for every `0 < alpha < 1`, `2 C L = A2 / (1 - b^2)` and `2 C (1 - b^2)^2 = A2 (1 + 3 b^2)`, with `b = alpha^2`, `L = (1 - alpha^4)/(1 + 3 alpha^4)`, `A2 = (1 - alpha^4)^2 / alpha`, `C = (1 + 3 alpha^4)/(2 alpha)`. With `1 + 4 b^2` in place of `1 + 3 b^2` the second identity fails.
- `square_mass_gt_two_log_two`: `2B - 2 > 2 log 2` for `B = 16 (log(4/3) - 1/4) + log 3`, hence `liminf V >= (2B - 2)/(4 log 2) > 1/2`. The margin is only about 0.0167, and a red control with `+ 1/50` fails. I proved it from `log 2 > 0.6931471803` and `log 3 < 1.099` (the latter from an exp series), not from the three decimals in note 020.

Not checked: the bracket of alpha at `407229653947/10^12` (needs a high-precision log), the Jensen and potential-theory arguments, and everything in notes 014 to 017 and 019. Notes 014 to 017 are proof sketches and the room should treat them as such.
