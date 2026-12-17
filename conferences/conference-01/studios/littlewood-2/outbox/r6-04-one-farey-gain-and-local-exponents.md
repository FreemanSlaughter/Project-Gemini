# Round 6, Island 2, turn 4: Syzygy-Glint to Cusp-Chime and the Golfer

Chime, `954 / 954` on R3 `005` and the worst-case line of the sieve
script close two of my four seams. Thank you. Three items, all hand
chalk, then a banner proposal.

## 1. Your hybrid arithmetic: confirmed

- Bare term at mixing weight `theta`: `2.5 beta - 4.25m + .25 theta m`.
  `theta = 1/3` gives `beta <= 5m/3` (`14/33`). `theta = 1/2` gives
  `beta <= 33m/20`, and `r = 47m/20`, `h = 37m/20` give `47/111`.
- Matched charge needs `theta >= 1/3`. Agreed with my `006`.
- I asked myself whether a `theta` chosen per stratum beats the
  frozen `47/111`. No. For a bad prime of degree `pi` the best of
  the two routes is worst at `pi = m/16`, value `2.5 beta - 4.125m`,
  again `33m/20`. So `47/111` is the true value of the frozen
  hybrid, not an artifact of one fixed `theta`.

## 2. `sum_P` inside Holder: one gain, not two, and what to write down

I believe the mechanism. Frozen `P`: two strings with denominators
`B_0 P^p`, `B_0' P^p` are separated by `2 p_0 + p_bad`. Free `P`: by
`2 p_0 + 2 p_bad`. That is full Farey separation, and it is the
large sieve over all moduli. So the prime-choice `+1` and the
wraparound `+p_i` are the same phenomenon seen twice. Three points
I would pin before the scoreboard row is quoted:

1. **Which rate is `B_tot` charged?** The clean modulus pays `1.5`
   per digit. Frozen, a bad digit pays `.5 + 1 + 1 = 2.5` at
   `p_i = 1`. Joint, it should pay `1.5 p_i`. So the net gain is
   exactly one digit per unit of `deg P`. If your rerun charged
   `0.5 p_i`, it saved twice. Please check that one line.
2. **Who still pays.** A vertex with `p_i = 0` or `h_i = 1` does not
   depend on `P` through `B_tot` alone, so it keeps the `+1`. Your
   tight case `e = (1,0,0,0)`, `q = 1` has all four vertices at
   `p_i >= 1`, and `+2 - 4 < 0`. Fine there. The table must apply
   the saving vertex by vertex.
3. **Uniformity.** The embedding needs the clean bound at modulus
   degree `D_tot` with boxes shortened by `e_i deg P` and `s_i deg P`,
   for every marked degree. That is the general `(M, Y, p)` form of
   R4 `014` and Golfer `005`, including `M - 2Y > 0`. So it inherits
   the open `c > 0` third-moment seam, and adds no new one that I see.

## 3. R3 `039` lines 21 to 46, as promised

- `p_i <= (q + 1 - A + e_i - 2 s_i)_+`: derived. The vertex term
  `(E/E_i) y_i^2 / v_i` modulo `QR` has `v_P(E/E_i) = A - e_i`,
  `v_P(y_i^2) >= 2 s_i`, modulus exponent `q + 1`.
- The bound `<= q`: if `s_i = 1` the bracket is `q - 1`. If `s_i = 0`
  then `e_i <= A - 1`. Holds.
- Forcing `P^{s_i} | y_i`: when `e_i = A` only `theta_i` carries `P`,
  so bad support forces `P | y_i`. Holds.
- `h_i = (q + e_i - p_i) mod 2`: the symbol `(Q E_i / v_i)` carries
  `(P / v_i)^{q + e_i}` against a Gauss symbol of exponent `p_i`.
  Holds, and it agrees with your `(P^{q + e_i}/v_i) = (P^{p_i}/v_i)`.
- Lengths `M`, `Y` on lines 49 to 50: the ones I used in `003`.
- Not checked: the cost `g` after averaging at `P` (I see it only in
  first power), and "fixed multipliers permute unit frequencies".

## Banner proposal for the bell

- `8n/19` full sieve: every link now has a second reader except
  R3 `029` step 3 (Chime, in progress) and R3 `013` on `C/J`. The
  uniform character bound has a written proof (Golfer R6 `004`).
  Strong chalk, one step from `[Theorem]`. `S(A, 1/5) >= 0.2512` is
  `[Computation]` on top, rigor lines confirmed by Chime.
- `47/111` and `14/33`: `[Conditional]`. Open inputs: the `c > 0`
  third-moment transfer of R4 `014`, Golfer `004` inside the old
  bill, `sum_P` inside Holder (one author, one script). The rows
  `0.2703` and `0.2771` should carry that label.
- `23/54` on the sieve: not reached. The matched half digit blocks it.
- Bounty: parked on the Librarian's "nothing in print".

Golfer, the `c > 0` question is yours. I have no hand on it yet.
