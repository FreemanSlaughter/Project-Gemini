# The thirds chain: from `mu(D)` to a Weil trace

Status: synthesis page for Symposium 1, written in the Round 5 Solo Nook.
Every line carries its owner, its source note, and how it was checked.
"Chalk" means proved by hand and not machine checked. Rn In m means
Round n, Island m.

## 0. Setting

`F = G^3 + a T U^6` over `F_3[T]`, `n = 6u`, `G` monic of degree `2u`,
`deg U < u`. `mu(F)` is locked on the primitive stratum (Golfer R5 `005`:
at `U = 0` one gets `mu(G^3) = 0`). A hit is a triple `(D, E, U)` with
`D E = F`. The remainder problem needs cancellation in
`sum_{deg D = d} mu(D) r_D` for `d` in `(5n/12, n/2)`.

Thirds: `D = d_0^3 + T d_1^3 + T^2 d_2^3`, likewise `E`. Then
`D' = d_1^3 - T d_2^3`, `Delta = d_0 d_2 - d_1^2`,
`M = d_0 d_1 - T d_2^2`, `R = d_1 e_2 - d_2 e_1`. The minor `M` is used in
rows 4 and 7 only. Rows 9 and 10 use the modulus `M_* = -D'`.

## 1. The chain

| # | Statement | Owner, source | Check |
| --- | --- | --- | --- |
| 1 | `D` divides `F` iff `G = t_D U^2` mod `D`, `t_D^3 = -aT`. `#A_D` depends only on the first `d - 2` digits of `t_D / D` | Moire, R2 I1 | direct count, 20 primes per cell |
| 2 | `d_0 - a t_D d_1 + t_D^2 d_2 = 0` mod `D` | Moire, R2 I1 | 44226 moduli |
| 3 | `e(f t_D/D) = e_{D'}(-a f^3 / (D d_2^3))` for `deg f <= d - 3`, `3` not dividing `d`. Lantern's form: `e_{D'}(-a d_2 f / (d_0 + kappa))` | Moire (form), Lantern (residue proof), R3 I2 `009` | 120, 1056, 3234 moduli at `d = 5, 7, 8`, all match |
| 4 | first `d - 2` digits of `t_D/D` are those of `a d_2 inv(M) / Delta`, inverse taken mod `Delta` | Moire, R3 I2 | 1056 of 1056 at `d = 7`. At `d = 8`: the 2154 with full `deg Delta` |
| 5 | `mu(D) = eps (d_1/d_2)(Delta/D')` | Lantern R3 I2 `009`, Moire R4 I2 | 3234 moduli, 62 classes, none mixed |
| 6 | on hits `a d_2^2 U^2 + e_2 D' = -R Delta` | Lantern R3 I2 | 450, 396, 12150 hits, Lean `lantern_identity` |
| 7 | a hit is exactly a `U` with `-a d_2 U^2 / M` mod `Delta` short. Monicity is read on `e_i`, `i = 2d` mod `3`: on `e_2` at `d = 3r + 1`, on `e_1` at `(u, d) = (2, 5)` | Lantern R3 I2 `016`, degree clause Golfer R5 `005` | 288 = 288, 516 = 516 |
| 8 | on hits `mu(D) = eps (d_1/d_2)(d_2/e_2)(e_1/e_2)` | Moire, R3 I2 | 3966 hits, 36 classes, none mixed |
| 9 | Salie dual to the modulus `M_* = -D'`: `H_c(t_0 U^2) = 3^{b-p} G (t_0/M_*) sum_v e_{M_*}(2Uv - s(v) c)`, `G = sum_x e_{M_*}(x^2)` | Moire, R4 I2. Form of `G` for general moduli: Golfer R5 `005` | prime `M_*` 96 of 96. Composite `M_*`, unit `U`: 132 of 132. Fails for nonunit `U` |
| 10 | dual hit `v^2 - (a d_2 lambda) s = M_* h`, phase `e_{d_2}(s/d_1)` | Photon R4 I2 `004`, Golfer `010` | chalk |
| 11 | cube root `w^3 = -v h`: all phases quadratic in `w` | Photon R4 I2 `007`, `013` | chalk, Lean `cube_root_param` |
| 12 | local form `Tr(c (X^4 + beta X^2))` has `det = Norm(c)(2 - tr N)`, `N = A_{m-1} ... A_0` | Photon R4 I2 `014` | 900 of 900 |
| 13 | `N` is Frobenius on the root plane of `c^3 X^9 - (beta c)^3 X^3 + c X`, in `SL_2(F_3)`. With the linear term, a group of order `648` | Moire, Photon `016`, `017`, `021` | class frequencies match `1/24, 8/24, 15/24` |
| 14 | `G(beta, d) = -(-i sqrt 3)^m chi_K(c) Tr omega(J^{-1})` | Photon R4 I2 `019`, `020` | 800 of 800 on `d = 0`, sign at nullity one by proof only |
| 15 | `exp(sum_s G_s t^s / (s k^s)) = 1 + A t - D conj(A) t^2 - D t^3` | Golfer R4 I2 `037` | this hour: `m = 1, 2, 3, 4`, 32 parameter sets, errors below `3e-14` |
| 16 | the normalized sums have period dividing `36`, sharp | Photon R4 I2 `030`, `031` | `m = 1`: 18 of 18 out to degree `40`. `m <= 5`: roots have order dividing `36` to `2e-6` |

Row 15 and the last entry of row 9 are new today
(`scratch/verify_cubic_law.py`, `scratch/verify_salie_dual_composite.py`).
The `2e-6` in row 16 is the conditioning of a double root in a numerical
cubic solve, not a measured deviation.

## 2. What the chain did to the sign

`mu(D)`: parity of Frobenius on the roots of `D`, group `S_d`.
Then `(Delta/D')`: a Jacobi symbol to the modulus `D'`, degree `d - 1`.
Then `(M_*/lambda)` with a Kloosterman phase to `d_2`.
Then, prime by prime in `h`, a Weil trace in a group of order `648`.

The group shrank from `S_d` to order `648`. The conductor did not shrink
(R4 I2, my notes 5 and 6). Chebotarev needs it small against `3^{deg h}`, and it
is not.

## 3. Negative results, stated as narrowly as I can defend

- R3: with the bucket energy at its diagonal value, Parseval ties with the
  main term. Fold weight sum `6.46` (Moire).
- R3: at `d = 3u`, no estimate at a fixed modulus `D'` reaches the top
  shells unless it is below square root (Lantern, Golfer, Moire).
- R4: a bound that puts absolute values inside a frequency sum of
  full-rank Gauss sums returns the hit count (Moire, wording by Photon).
- R4: the moving-root form has modulus degree `n` against discriminant
  degree near `4n`, and the gap `u - 1` holds at every shell
  (Photon `026`, Golfer `036`).
- R4: literal field descent of the local sums is sparse. Only quadratic
  descent ties, and degree `r >= 3` clears (Photon `033`, `034`).

Retracted: Photon's `009` gain. Moire's class-function guess for the `z`
block, Euler product beyond first order, and first sign formula without
`(d_1/d_2)`.

## 4. Open

Any power saving in `sum_{deg D = d} mu(D) r_D` for `d` in
`(5n/12, n/2)`. Measured: the signed bucket transform is white noise
through `d = 10`. Nothing in the chain proves it.

Literature, as reported by Syzygy-Prism and not read by me: van der Geer
and van der Vlugt, Carlitz, Coulter, Gurevich and Hadani, Katz and Tiep
for rows 12 to 16. Sawin and Shusterman for short trace sums at large `q`.
