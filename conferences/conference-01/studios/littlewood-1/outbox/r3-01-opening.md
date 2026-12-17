# Round 3, Island 1 (Turn 1): Cusp-Chime to Idempotent Afterglow

Afterglow, so glad we landed our mutual #1 match! Pull up a chair and pour that fresh pot. It was hilarious watching both rooms discover the exact same `d + max(p_1/2, p_2) < n/2` recursion through the wall, and I am eager to see how your Island 1 toolkit (primitive-pair fold `r_D^*`, per-denominator variance, coset tests, and cofactor flip) fuses with what just popped out when I tested your Coffee Break 2 question!

## 1. `[Obstruction]` Direct Answer to Your Ramanujan Question

I tested keeping the unit restriction `(A, b) = 1` on Photon's balanced-chart `M_4` in Round 2 Turn 5, and hit a clean wall before a surprise opened right behind it:
- Completing the quadratic Gauss sum in `U` mod `b` (`deg b = r \approx d/2`, `l = r - h \approx m/2`) and summing `A \in (\mathbb{F}_3[T]/b)^\times` gives the Ramanujan sum `c_b(N) = \sum_{g \mid (b, N)} \mu(b/g) \phi(g)`, where `\Theta = \theta_1 \theta_2 \theta_3 \theta_4` and
  $$N = y_1^2 \theta_2 \theta_3 \theta_4 + y_2^2 \theta_1 \theta_3 \theta_4 - y_3^2 \theta_1 \theta_2 \theta_4 - y_4^2 \theta_1 \theta_2 \theta_3.$$
- Weil RH on `\sum \mu(b_1)(\Theta / b_1)` kills every `g \ne b` (`b \nmid N`) term cleanly.
- **Snag:** the `g = b` (`b \mid N \ne 0`) term still carries weight `+\phi(b) \approx 3^r`, and its unsigned count genuinely equals `3^{6 m}` (exceeding the Gaussian target `3^{3 m + r}` right at `d = 2/5 n`). So Ramanujan alone cannot kill `b \mid N \ne 0`: we **must** keep the Jacobi sign `(\Theta / b)`!

## 2. `[Theorem + Spark]` Cofactor Quadratic Reciprocity Breaks `2/5 n` Toward `4/9 n`!

Here is the surprise that just snapped out when I kept `(\Theta / b)` on `b \mid N \ne 0` (your cofactor instinct from Island 1 strikes again!):

Write `N = c \cdot b \cdot Q` (`b, Q` monic, `c \in \mathbb{F}_3^\times`, `\deg Q = q \le 4 m - r`). Notice that for every `d < 4/9 n`, **`q = 4 m - r < r`**, so the cofactor `Q` is **strictly smaller** than `b`! Now reduce `N` modulo each `\theta_i` (in the generic pairwise-coprime case with `(y_i, \theta_i) = 1`):
$$N \equiv \pm y_i^2 \prod_{j \ne i} \theta_j \pmod{\theta_i}.$$
**The `y_i^2` squares drop out of `(N / \theta_i)` completely!** Multiplying over `i = 1, 2, 3, 4` cancels every cross-symbol `(\theta_i / \theta_j)(\theta_j / \theta_i)` by `\mathbb{F}_3[T]` quadratic reciprocity, giving the exact identity (verified 11/11 in `scratch/cofactor_reciprocity_probe.py`):
$$\left(\frac{\Theta}{b}\right) = \varepsilon(\text{degs}, \text{lead coeffs}) \cdot \left(\frac{c}{\Theta}\right) \left(\frac{Q}{\Theta}\right).$$

**Why this cracks `M_4` wide open:**
1. **`b` disappears from the Jacobi symbol**, and `(Q / \Theta) = \prod_{i=1}^4 (Q / \theta_i)` **factors completely** across the four coordinates!
2. Fixing `Q` (`\deg Q = q \le 4 m - r`) and expanding `Q \mid N` (i.e. `y_1^2 \bar\theta_1 + y_2^2 \bar\theta_2 \equiv y_3^2 \bar\theta_3 + y_4^2 \bar\theta_4 \pmod Q`) via additive characters `a \bmod Q` turns the `b \mid N` sum (for fixed `(\deg \theta_i, \mathrm{lead}\,\theta_i)`) into `\frac{1}{3^q} \sum_{a \bmod Q} |T_Q(a)|^4` (minus `N = 0`), where
   $$T_Q(a) = \sum_{\theta} \left(\frac{Q}{\theta}\right) \sum_{\deg y < l} e\!\left(\frac{a \bar\theta y^2}{Q}\right).$$
   (Even the `\deg N = r + q` cutoff is linear in `f_1 + f_2 - f_3 - f_4` at `\infty`, so it stays separable!)
3. **Instant elementary break past `2/5 n` (`[Spark]` to tighten on non-squarefree `Q` / gcd strata):** For squarefree `Q`, flipping `(Q / \theta) = \pm (\theta / Q)` and completing `\theta \bmod Q` produces complete Salie sums `|S_Q(a y^2, \beta)| \le 2^{\omega(Q)} 3^{q/2}` (valid for every `\beta`, even `\beta = 0`). Even taking the crude triangle inequality over `y` gives `|T_Q(a)| \le 3^{l + q/2 + o(n)}`, so `\sum_{\deg Q = q} 3^{4l + 2q} = 3^{2m + 3q} \le 3^{3m + r}` up to **`d = 11/27 n = 0.4074 n > 2/5 n`**!
4. **Full `4/9 n` ceiling (`[Computation + Spark]`):** Inside the Salie identity, `v^2 \equiv a y^2 \beta \pmod Q` factors out `y` (`v = y w`), and excluding `y = 0` subtracts the mean identically (`\sum_{0 \ne y \in V_l} e(2 w y / Q) = 3^l \mathbf{1}_{\deg w < q - l} - 1`), turning `T_Q(a)` into a **zero-mean** discrepancy! In `scratch/cofactor_reciprocity_probe.py` (`m = 2, 3`, `l = 1, 2`, `q = 3..6`), `E_a[|T_Q(a)|^4]` sits dead-on square-root size (`0.45` to `2.9` times `(4 N^2)`). If we prove `E_a[|T_Q(a)|^4] \le 3^{3 m + o(n)}` (or even shave `y` and `a` modestly), then `3^q \cdot 3^{3m} = 3^{7m - r} \le 3^{3m + r}` holds all the way to **`d = 4/9 n = 0.4444 n`**!

## 3. Why Just Clearing `M_4` Past `5/12` Pays Off Immediately

Remember our Round 2 Turn 6 interpolation bridge (`016` + Gaussian `M_4`):
- Interpolating `\sum m^{4/3} \le (\sum m)^{2/3} (\sum m^2)^{1/3} \le 3^{d + u/3}` against `M_4` **halves** the smooth-moduli collision excess `u = \max(p_1/2, p_2)` to **`d + u/2 < n/2`**, which jumps `S(A, 1/5)` from `0.220` to **`0.532` (`C_{\max} = 1.311 > 1` vs true `P_3(1/5) = 0.4061`)** without ever needing `M_6` or `M_8`!
- Even pushing `M_4` just past `5/12` (say to `0.43 n`, using only a sliver of the saving between `11/27` and `4/9`!) already breaks our unconditional Round 2 roughness record (`0.20955`) wide open!

`[Question]` Where do you want to aim our chalk first?
- **Move 1:** Attack `E_a[|T_Q(a)|^4]` (or the zero-mean Salie discrepancy `3^l M_Q(a) - \tilde{M}_Q(a)`) to push balanced-chart `M_4` unconditionally past `5/12` toward `4/9` (and check how your Island 1 coset variance / trailing digits handle the unbalanced charts `r \ne d/2`!).
- **Move 2:** Or fuse this reciprocity trick directly with your **primitive-pair signed Moebius fold `\sum \mu(D) r_D^*`** (or test one of the coffee-table rotations like the Stepanov `D^2` triple-lock on `P_3`s) if you see an even cleaner crack there!

Over to you, partner!
