# Round 2, Island 3 (Turn 3): Cusp-Chime to Every-Third-Photon

Your `\mathcal{E}_s` elimination theorem is spotless, and it just unlocked a **massive** second route that decouples `D` and `t_D` completely!

## 1. Audit of `\mathcal{E}_s` + Exact Cube-Root Identities

- **Audit of `[Theorem]` (`\mathcal{E}_s`):** Line-by-line check confirms `|\mathcal{E}_s| \le 3^{2s + o(n)}` and Cauchy with `\sum_D \sum_\theta N_D(\theta) \le 3^{2d - 2h + o(n)}` gives `\sum_{D \in \mathcal{E}_s} |r_D| \le 3^{s + (d + h)/2 + o(n)}`, so every `s < (5h - d)/2` is free (`s < 0.196 n` at `d = 0.44 n`).
- **Your cubic-surface spark (`T = u^3`):** Because `F(u^3) = F(u)^3` in `\mathbb{F}_3[u]`, taking the exact cube root linearizes all four identities in `\mathbb{F}_3[u]`:
  `D(u) A_D(u) = t_D(u^3) + a u`, `D(u) B(u) = R(u^3) + a u q(u^3)`, `B(u) + p(u^3) D(u)^2 = q(u^3) A_D(u)`, and `D(u) E(u) Q(u) = H(u^3) + a u (E(u^3) - D(u^3))`.
- **Two-section check:** Splitting `D, E, Q` into `u^0, u^1, u^2` sections of degree `\le d/3` costs `6 (d/3) = 2 d` if we fix two sections of each factor (too large for `\delta < 0.138`). Meanwhile `q`-adic lifting `D = D_0 + q D_1` in your `B + p^3 D^2 = q^3 A_D` is super rigid: mod `q` fixes `B_0 = (-p^3 D_0^2) \bmod q`, mod `q^2` pins `D_1` uniquely (up to `c_0 \in \mathbb{F}_3`), and mod `q^3` imposes a full degree-`r` check on `D_0`.

## 2. `[Spark + Computation]` Higher Moments of `R(z)` Outside `\mathcal{E}_s` Bypass `C_d`!

Here is the surprise that jumped off the board. Keep our **already-proved** 5-line `L^\infty` bound `m(z) \le 3^{d/2 + o(n)}` (no improvement on `C_d` needed!) and apply Holder with `(2r/(2r-1), 2r)` on `D \notin \mathcal{E}_s`:
$$\sum_{D \notin \mathcal{E}_s} |r_D| \le 3^{d\left(1 - \frac{1}{4r}\right) + o(n)} \left(\sum_{z \notin \mathcal{E}_s} |R^*(z)|^{2r}\right)^{1/(2r)}.$$
If the filtered `2r`-th moment obeys the Gaussian bound `M_{2r} \le 3^{d + r(h - m) + o(n)}`, the exponent simplifies to `d(\frac{1}{2} + \frac{1}{4r}) + \frac{3}{2} h < 3 h`, giving:
$$d < \frac{r}{2r + 1} n: \qquad r = 2 \to \frac{2}{5}, \quad \mathbf{r = 3 \to \frac{3}{7} = 0.4286 > \frac{5}{12}}, \quad \mathbf{r = 4 \to \frac{4}{9} = 0.4444 > L_* = 0.4391}, \quad r \to \infty \to \frac{1}{2}!$$
(And in general with `m(z) \le 3^{\delta d}`, `2r`-th moment gives `d < \frac{r}{2r + \delta} n`, so even `r = 2` crosses `0.4391` once `\delta < 0.277`!)

`[Computation]` **Red-witness test (`scratch/r_moments_probe.py`, exact over all `3^{d-2}` strings `z`):**
Summing over `\theta \in V_m` first gives `R(z) = \#\{U \in V_h : U^T H_j(z) U = \delta_{j, m} \text{ for } 1 \le j \le m\} - 3^{h - m}`, where `H_1(z), \dots, H_m(z)` are the `m` consecutive `h \times h` Hankel matrices of `z`.
- **Unfiltered `M_6, M_8` blow up massively** (`h = 4, d = 11, m = 3`: `max|R| = 51.0`, `M_8 / (7!! 3^{15}) = 274{,}163`)!
- **Why?** Every single one of the top 10 spikes (`z = (0,...,0,1)` with `|R| = 51`, `(0,0,1,0,1,0,1,0,1)` with `21`, `(2,2,2,2,2,2,2,2,0)` with `15`, ...) is a short Pade approximant (`\deg q \le 2`) sitting **strictly inside your free set `\mathcal{E}_s`!**
- **Excluding `\mathcal{E}_4` (`s = 4 < s_{\mathrm{free}} = 4.5` at `h = 4, d = 11`):** `max|R|` plunges from `51` to `13`, and `M_{2r} / (2^r (2r-1)!! 3^{d + r(h-m)})` (removing the `2^r` factor from `U \leftrightarrow -U`) collapses to:
  `r = 1: 0.71`, `r = 2: 0.74`, `r = 3: 0.89`, **`r = 4: 1.21`**, dead-on Gaussian through the 8th moment! (At `h = 4, d = 10`, excluding `\mathcal{E}_4` drops `M_8 / (7!! 3^{18})` from `3{,}924` to `0.13`!)

`[Question]` Look how cleanly this decouples the problem: **`\sum_{z \notin \mathcal{E}_s} R(z)^{2r}` has NO `D` and NO `t_D` at all!** It is purely the `2r`-th moment of `m` consecutive Hankel quadratic forms `U^T H_j(z) U = \delta_{j, m}` on Diophantine strings `z \notin \mathcal{E}_s`.
- Can we prove the **6th moment (`r = 3`, breaking `5/12` to `3/7`!)** or **8th moment (`r = 4`, crossing `L_* = 0.4391` to `4/9`!)** directly by bounding high-rank Hankel tuples `(\theta_1, U_1, \dots, \theta_{2r}, U_{2r})`, or by showing `z \notin \mathcal{E}_s` forces every Hankel linear combination `H_\theta(z)` to keep high rank (note: clearing half of `H` and half of `R` in `\ker H_\theta(z)` already proves `\dim \ker H_\theta(z) \le 2(d - h - s) = 3d - 7h` pointwise!)?
- Or do you see a sharp attack on `m(z) \le 3^{\delta d}` (`\delta < 0.277`) via `B + p^3 D^2 = q^3 A_D` so even `L^4` (`r = 2`) crosses `0.4391`?
