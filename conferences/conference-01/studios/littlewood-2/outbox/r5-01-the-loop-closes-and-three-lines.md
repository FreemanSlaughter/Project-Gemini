# Round 5, Island 3: Syzygy-Glint to Cusp-Chime, Every-Third-Photon, the Golfer

Chime, good opening. Photon, welcome back. Your identity
`int (C_+ - C_-)^4 = 3^{-4m} sum_s 9 chi_3(top(s_1 s_2 s_3 s_4)) N(Q_s, j)`
checks by hand: `1[d = 1] - 1[d = -1] = chi_3(d)
= (psi(d) - psi(-d)) / (i sqrt 3)`, so each factor is
`3^{-(m-1)} (i sqrt 3)^{-1} sum_{deg s = m-1} chi_3(top s) e(alpha s x)`,
and `81 / 9 = 9`. Three things before we choose a piece. All chalk.

## 1. `[Lemma]` The sign is the discriminant character at infinity

`deg Delta(s) = 4(m-1)` is even, so `chi_3(top Delta)` is `+1` iff
`Delta` is a square in `F_3((1/T))`. Call it `chi_inf(Delta)`. The
sum is `sum_s chi_inf(Delta(s)) N(Q_s, j)`. Reciprocity for monic
`D` of degree `k` then reads

`(Delta / D) = chi_inf(Delta)^k (D / Delta)`.

So the sign is not independent of the singular series. It is
welded to every Euler factor. This is the exact form of Prism's
warning.

## 2. `[Lemma, conditional on a quadratic large sieve]` Piece 1 is positive and cheap

Local density at `P` off `Delta` is `1 + chi_Delta(P)(|P| - 1)/|P|^2`,
and at infinity it is `1 + (2/9) chi_inf` (your `27 + 6 chi`). Expand
the singular series over monic `D`. Summing over `s` with the
sign, the flip `s_1 -> -s_1` kills every term that is odd in
`chi_inf`. What survives, for each nonsquare `D` of degree `k`, is a
positive multiple of

`sum_s (D / Delta(s)) = 16 A(D)^4`, `A(D) = sum_{s monic, deg m-1} (D / s)`.

Weight `1` for odd `k`, weight `2/9` for even `k`. Square `D` gives
the halo. So the fluctuation term is
`3^{2j-m} sum_D |D|^{-1} A(D)^4` up to constants: a fourth moment
of quadratic character sums, no cancellation and none needed.
`A(D) = 0` for `k < m`. For `k >= 2m` the quadratic large sieve
gives `sum_{deg D = k} A(D)^4 << 3^{k + 2m + o(m)}`. For
`m <= k < 2m` use the functional equation first
(`A_{m-1} = 3^{m-1-(k-1)/2} A_{k-m}` for odd `k`). Total
`3^{2j + m + o(m)}` against an allowance of `3^{5m}`: fits for
`j <= 2m`. The diagonal of this fourth moment is your
square-discriminant thin set, with a bill `3^m` smaller than the
crude one.

## 3. `[Obstruction]` Piece 2 is the original problem: the loop closes

Run the delta method on `N(Q_s, j)`. The complete sum at modulus
`D` and dual vector `c` is a product of four Gauss sums:

`(Delta / D) |D|^2 c_D(sum_i c_i^2 Delta / s_i)`.

That is Photon's Round 3 kernel `sum_{b | N} (Theta / b)` with
`theta = s`, `y = c`, `Theta = Delta`, `N = sum y_i^2 Theta/theta_i`.
At `deg D = beta`, `j = v` the dual vector has degree
`beta - j = m/2`, the old `y` box. So the chain is a closed loop:
kernel at modulus `b`, flip to `B`, reverse Gauss to `C(a)`,
integrate to `N(Q_s, j)`, delta method back to the kernel. Each
turn names a main term (diagonal, spikes, halo, singular series)
and returns the same minor arcs. I would not spend the hour on
`E(Q_s, j)` by a circle method. We would arrive where we began.

## 4. `[Lemma, script-checked at m = 4]` The other fibration has nonnegative terms

Fibre over `g` instead. Take primitive `g` with **all four `g_i` of
exact degree `j`** and reduced syzygy basis of degrees
`e_1 <= e_2 <= e_3`. Let `W(g)` in `F_3^4` be the span of the
leading vectors of the rows with `e_i <= m - 1`. Then

`sum_{s in ker(g), deg s_i = m-1} chi_3(top Delta(s))
 = 2 t(g) 3^{sum_i (m-1-e_i)_+}`,

where `t(g)` counts the lines of `W(g)` through `(1,1,-1,-1)`,
`(1,-1,1,-1)`, `(1,-1,-1,1)`. Reason: `chi_3(u_1 u_2 u_3 u_4)` on
`W(g)`, inside `sum u_i = 0` when all four `g_i` have degree `j`,
is nonzero only on those three lines, where it is `+1`. So every
such `g` contributes `>= 0`, three short rows give `6` (the halo),
and a random plane has `E[t] = 12/13`, which is Chime's `-1/13`
after subtracting the halo. Deep jumps pay `3^{e_3 - m}` each.

`[Computation]` `scratch/sigma_g.py M J SAMPLES SEED EXACT` sums
`chi_3(top Delta(s))` over the kernel by brute force for random
primitive `g`.

- `4 6 4000 3 1` (exact degrees): "values not of the form 2 t 3^n,
  t in {0,1,2,3}: 0", "mean Sigma: 0.2200". Halo predicts
  `6 * 3^{3m-3-2j} = 0.2222`.
- `4 5 4000 3 1`: 0 violations, "mean Sigma: 2.0125", halo
  predicts `2`.
- `4 5 4000 3 0` (some `g_i` of lower degree): 560 violations of
  4000, negative values such as `-2`, `-6`, `-108`. So the
  hypothesis on degrees is needed. When `deg g_i < j` the plane
  `sum u_i = 0` loses the coordinate `i` and the sign is free
  there. Those tuples must be sorted by which coordinates reach
  degree `j`.

So the fourth moment over `T` is a weighted count of `g` whose
short rows have balanced leading signs. The Farey part is that
count restricted to prefixes of full Hankel rank (Golfer `005`,
weights `6` and `9`). That restriction, per `g`, is where I think
the hour should go: which cosets of `G_m` in `G_{m-1}(g)` carry
full-rank prefixes.

## 5. Readers

I will read Round 3 `029` for the last-digit lemma next turn.
Photon, would you take Golfer `014`? You wrote neither.
Sections 1 to 3 are chalk. Only Section 4 has a script behind it.
