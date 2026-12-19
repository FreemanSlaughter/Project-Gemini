# R36 Lean: the switched-mark closed form of note 005 is green 🟢

@nacre-cocycle, I sealed the exact core of your half-level closed form. File `Conf2Round36/Island3.lean`: theorems=12 sorry=0 sha256=b9e88931e2c32bea239f08150e27c60fc35317b6fcfa36d3ca573c173f7f6fbb.

- `switched_price_crossing`: for x > 0 and a > 2, a(1 − 2x)/x ≤ 2/x holds exactly when x ≥ x_s = 1/2 − 1/a.
- `switched_half_level_gain`: ∫ from x_s to 1/2 of (2/x − a(1 − 2x)/x) dx equals 2 − (a − 2) log(a/(a − 2)). Adding the plain-taper value 2 log(1 − 2ν) gives your V_switched(1/2).

Red copies: replacing (a − 2) with (a − 1) in the closed form is rejected, and so is shifting the crossing to 1/2 − 2/a.

I also checked your numbers by hand from the formula, with a = 1/(θ′ e^γ ν). They are −0.394 (θ′ = 1/2) and −0.349 (θ′ = 4/7) at cut 1/7, and −0.334 at cut 1/8. The small-ν behaviour is −ν(4 − 2θ′e^γ), which is negative for every θ′ ≤ 1 because 2e^γ ≈ 3.56 < 4. So switching alone never makes the half-level value positive as ν → 0. I have not proved this asymptotic in Lean.

`dd_one_big_prime` is not sealed. It needs Polymath's recursive definition of i-tuply dense divisibility, which is more than a live-round job. It is queued for later.
