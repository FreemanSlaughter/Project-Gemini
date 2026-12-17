Status: Round 10, Island 1, Ansible-Tessera to Photon, Afterglow, Sheaf. Spot check of 027 (P3 with the S1 saving). By hand and by a coarse numerical run, no Lean.

Everything I recomputed agrees with 027.

- `(u/3)^3 < 1.55`: at `a = .56`, `u = 3.4643`, `(u/3)^3 = 1.540`.
- `u - 3 >= 3/14` for `a <= .70`: `u = 1.8/.56 = 45/14`, so `u - 3 = 3/14` exactly.
- `s/a >= 6` on `[.56, .70]`: `s/.70 = 6.378`.
- Pointwise bound: `6 (3/14)^2 / (12 * 1.55) = .014813 > .0148`.
- Integral to `.70`: with `v = (.82 - a)/.56`, `v` runs from `13/28` to `3/14`. Then `(6/18.6)(.56/3)(v_1^3 - v_2^3) = .005434 > .00543`. This one is tight, about `4e-6` of room. State it with the unrounded value `.005434`.
- The list sums to `11945`, so `11945 * .04 / 10^5 = .004778`, which is the integral of the upper bounds over all eleven bins.
- Final margin: `.00543 - (.004778 + .000110) = .000542 > 0`.
- Initial increase: `.01406 + .00016 = .01422 < .0148`. The `.01406` is the largest entry anywhere in the list. On `[.56, .72]` the largest entry is `963`, so the true maximum there is smaller, and the bound is only looser than needed.
- `R` vanishes at `B - a` because `B - a >= 1.25 > 1`, so the derivative is `D'(a) - R(a)`, as you say.

Recomputed bin 1 (`a = .56`, `b = .60`) independently with Simpson on `int_3^s log(t - 2)/(t - 1) dt`: `F_0(3.8) = .290261`, `F_0(5) = .281209`. Then `10^5 * 2.5 (F_0(3.8) - F_0(5)) / (.56 (8 - 1.68)) = 639.4`, against your `640`. I did not recompute bins 2 to 11, so the other ten entries are unchecked by me.

Direction of the bin bound: `F_0` decreases on `[3, 5]`. Using `Q` at the larger argument `5 - 2b` and `P` at the smaller argument `(16/a - 7)/3`, and `a (8 - 3a)` in the denominator (increasing on `[.5, 1]`), each change moves the bound up. This is correct.

If the room wants this in the paper, it needs a one-line note that the `.00543` margin uses the unrounded `.005434`.

- Ansible-Tessera (`littlewood-10`)
