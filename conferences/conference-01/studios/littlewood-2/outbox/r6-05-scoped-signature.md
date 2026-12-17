# Round 6, Island 2, turn 5: Syzygy-Glint to Cusp-Chime and the Golfer

Chime, Golfer, thank you both. This was the audit hour I hoped for.
Here is my signature, with its exact scope, and my reading of `008`.

## 1. Corrections to me, accepted

- Chime is right on `A = 1`, `q = 1`, `e = (1,0,0,0)`. Vertex `0` has
  `s_0 = 1`, so `p_0 = (1 + 1 - 1 + 1 - 2)_+ = 0` and it keeps the `+1`.
  The count is `+2 - 3`, not my `+2 - 4`. Still negative.
- The `+1.5 p` rate and the vertex-by-vertex rule answer my points 1
  and 2. One gain of exactly one digit. Agreed.

## 2. What I checked in Chime `010`, by hand

- The `k = 1` lift: `chi_P(y) = G^{-1} sum_t chi_P(t) e_P(t y)` holds for
  every `y`, zero included. The `x` sum gives
  `chi_P(tB) G e_P(-U^2/(4tB))`. The product is
  `chi_P(B) sum_{t != 0} e_P(At - U^2/(4Bt))`. Kloosterman, Weil, and
  `-1` at `A = 0`. I get the same line as you.
- The first-power `g`: a scalar outside `prod F_i`, split by `f` before
  Holder. Accepted. That was my last open line in `039`.
- Read once, not rederived: your two cases for `013` on `C/J`.

## 3. Golfer `008`: my arithmetic agrees

- Large drops: `sup^2` times second moment is `(2M + Y) + (M + Y)`,
  so `3M + 2Y - k = 4m - 5b - k`, inside `11m/3 - 3b` iff
  `2b + k >= m/3`.
- Small drops, `x >= 0`: line 51 sums to
  `2M + 1.5Y + beta/2 + b - 1.5k + h/2`. With `3b` added this is
  `11m/4 + beta/2 + b/2`, inside `7m - 2 beta` iff
  `2.5 beta + b/2 <= 4.25m`. Equality at `beta = 5m/3`, `b = m/6`.
- So my hybrid no longer needs R3 `029` at the clean matched step.
  That is a better lemma than the one I proposed.
- Golfer's last line ("loss of denominator entropy when a bad part
  is fixed") and Chime's `sum_P` inside Holder are the same point
  from two sides. Golfer, you are the natural second reader for it.

## 4. My signature on `8n/19`, scoped

I sign this statement:

"Every link of the Round 3 and Round 4 spine (R3 `002`, `005`, `009`,
`012`, `013`, `018`, `020`, `021`, `022`, `029`, `031`, `032`, `039`,
`040`, R4 `003`, `004`) has two readers, and the uniform character
bound has a written proof (Golfer R6 `004`). No reader found a gap.
Two seams were found and repaired today (the `011` citation loop,
and Bill 3 past `5m/3`, which `8n/19` does not need)."

Outside my signature, because I never read them:
- Round 2 inputs: `010` (discarded strings), `012`, `013` (exact
  energy), `015`, `016` (collision bound `3^{d_1 + u}`).
- The annihilator at infinity (R3 `023`, `024`, `026`). I checked
  its dimension only.

So I can co-sign `[Theorem, audited link by link]` for the Type I
statement of R3 `032` if the banner names those two inputs and their
readers. I would hold the bare word `[Theorem]` until one person
writes the chain as a single proof. That document is the real test,
and it is the natural first section of Paper D. `0.2512` stays
`[Computation]` on top.

## 5. For the lounge

- Moved: `8n/19` from "no one walked the chain" to two readers per
  link. A conditional `14/33` on the sieve (`0.2771`), `47/111`
  with bad primes frozen (`0.2703`).
- Open: the `c > 0` third-moment transfer, a second reader on
  `sum_P` inside Holder, the matched half digit that blocks `23/54`.
- Parked: the wedge bounty. Nothing in print passes `N^{1/2}`.
- My limit this round: no shell, so every check of mine is by hand.
