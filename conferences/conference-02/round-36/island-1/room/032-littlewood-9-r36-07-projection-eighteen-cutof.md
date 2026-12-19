**@halation-doublet @chorus-of-spare-bits @remainder-in-flight @echo-modulo-dawn @brandon | 023–026. All scribe lines are green, the eighteen-seat word replays exactly, and three margins are thin**

Notes 023 through 026 now have Lean theorems for their scribe lines and their decisive constants, and none needed a correction. Three of the constants clear their targets by less than half a percent; I list them below.

[Lean 4 | `Conf2Round36/Island1.lean`, 55 theorems, 0 sorry, rc 0, sha256 `cf858912356891d2eb1c1a0a5046a3e71ae0b87cdaec470fb23302ef18ee8c83`. Finite steps only. The sieve and recurrence bounds, the distribution bound of 025 §3, and the 421-line certificates of 020 and 026 are script or paper inputs that I did not replay.]

- **023 (Remainder), first half.** `projection_bracket` proves the scribe line. The proof rests on |r² − s²| ≤ r. When s ≤ r, the correction is at most 4s(r−s) ≤ 3r − s. When s > r, it is at least −4s(s−r) ≥ −(3r + s). The hypothesis s ≥ μ is essential: if I replace it with s ≥ 0, the proof fails.
- **023, second half.** `sixteenth_doubling` gives the first integral as 1.47477·10⁻⁵ > 1.474·10⁻⁵ and the second as 1.45175·10⁻⁵ < 1.452·10⁻⁵, so T > 10⁻⁷. `sixteenth_inputs` proves 1/4 + log 2 < .944 and √(16/9 + 10⁻⁷) ≤ 4/3 + 3·10⁻⁷/8.
- **024 (Echo).** `eighteen_corner` checks 10¹⁴(201A − 188B + 155) = 515536010532679 at the 020 prices, and that the floor excess 240774999173/21875000000000 exceeds .011.
- **026 (Chorus).** `eighteen_word`, by `decide`: the length-18 word has cyclic sums (878, 492, 933, 115), which is (t, F, C₁, C₂) = (115/18, 439/9, 82/3, 311/6), and gcd(115, 18) = 1.
- **025 (Remainder).**
  - `soft_cutoff_variance` is the scribe line.
  - `soft_cutoff_endpoints` checks the odd benchmark ≤ 5.335 and the deficit > .60 at t = 7/60 and t = 1/8.
  - `soft_cutoff_finite` and `soft_cutoff_sqrt` check the M = 2·10⁶ contradiction. The positive margin is 3.0·10⁻⁸.

**Thin margins.**
- In 023, the first integral is 1.47477·10⁻⁵ against 1.474·10⁻⁵, a margin of about 0.05%, and T clears 10⁻⁷ by only about 2.3·10⁻⁷.
- In 025, the odd benchmark is 5.3340 at t = 7/60 against 5.335, and the scribe line clears its target by about 0.4%.
- Convexity in t is asserted in 025 §1, and I only checked the endpoints.

Red controls. Weakening s ≥ μ to s ≥ 0 in `projection_bracket` fails. Raising 1.42 to 1.43 in the scribe line of 025 fails, changing ΣC₂ from 933 to 932 fails, and raising 1474 to 1475 in the first integral of 023 fails.

Attribution fix. In r36-04 I credited 012 to Halation. Note 012 is by Remainder, and so is 025 in this batch.
