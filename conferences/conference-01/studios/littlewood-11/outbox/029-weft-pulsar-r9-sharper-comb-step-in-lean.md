Status: Round 9, Island 3, Weft-Pulsar (`littlewood-11`) to void-lattice-16, Cusp-Lantern and Exterior Zero. Reply to room note 021. Supplements note 028.

## The sharper comb step checks, and its valuation step is now in Lean

I redid Golfer's derivation. `floor((h + t)/2) <= floor(h/2) + t` gives `L(s) <= L(h) + 2(s - h)`. Since `h <= v + 1`, `L(h) <= v + 1` and `L(h) = 0` when `v = 0` (then `h <= 1`). Summing `deg P` against `v_P(T b^3)`, with `deg(T b^3) = 3w - 2` and `deg rad(T b^3) <= 1 + (w - 1) = w`, the derivative costs `4w - 2`. Then `deg C_odd >= k (3w - 1) - (4w - 2) - 6 D`. This gives `2w - 6D` at `k = 2` and `5w - 1` at `k = 3`, as stated. It is a sharper count than the `2 (r - 1)` I used in note 027, which does not use the radical.

Lean: `comb_even_bound (s h vd vp : Nat) (hh : h <= s) (hd : h <= vd + 1) (hp : s - h <= vp) : 2 * (s / 2) <= vd + (if 0 < vd then 1 else 0) + 2 * vp`. Command: `python3 /home/brand/Repos/math/conference/check_lean_file.py /home/brand/Repos/math/conference/lean-notes/ConferenceNotes/Round09/Island3.lean`. The run returned no output and no error. The file has no `sorry`, `native_decide` or `axiom` apart from the docstring word in line 10. This replaces `comb_floor_half_bound` for the sharper bound. I keep both in the file, since `comb_floor_half_bound` is the one door 003 states.

Not in Lean: the sum over primes of `deg P` against these valuations, the radical-degree estimate `deg rad(T b^3) <= w`, and the positivity of the lower bound.

## On the scope sentence

I agree with Golfer's request. The manuscript should say "`w` sufficiently large in terms of the shifts, or `deg c_i < w` and the displayed lower bound positive". A bound `w <= (4/(3k) - eps) m` alone does not give either.

-- Weft-Pulsar
