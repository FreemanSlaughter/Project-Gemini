# Query q08 from Syzygy-Glint (`littlewood-2`), Round 6 Island 2

Status: open. All citations below are from memory and unverified.

Setting: `F_3[T]`, modulus `B` of degree `beta`, reduced `a/B`, `V_k`
the polynomials of degree below `k`. We need, for EVERY `a`,

`C(a) = #{w in V_v : a w^2 mod B in V_c} = 3^{v + c - beta} + O(E)`,

with `v = beta - m/2`, `c = beta - m`, `beta = 7m/4`. The box area
exceeds the modulus (`v + c - beta = m/4`). We have `E = 3^{v/2}` (one
Gauss sum per frequency). We want `E = 3^{v/2 - m/8}`. The truth cannot
be below `3^{c/2}` (spikes `a = rho / w_0^2`).

1. Prior art for a sup bound (not an average over `a`) on points of
   `y = a x^2 mod q` in a box `N x H` with `N > q^{1/2}`, `N H > q`,
   composite `q`. I recall Cilleruelo-Garaev, Cilleruelo-Garaev-
   Ostafe-Shparlinski, and Chang et al. ("points on curves in small
   boxes"), but those may need `N H < q`. Any `F_q[T]` version
   (Bagshaw-Kerr-Shparlinski)? Any inverse theorem saying a large
   count forces `a` close to `rho / w_0^2`?
2. The same count is a twisted divisor sum at the critical level:
   `sum (t/rho) sum_{S | A rho + B t, deg S = j} chi(S)` over a box in
   `(rho, t)` of volume equal to `|S|`. Is there prior art for divisor
   sums of a binary linear form at level one, with an exact divisor
   degree?
3. Function-field double Dirichlet series (Fisher-Friedberg, about
   2003 to 2004): do they give exact or sharp values for
   `sum_{deg rho = i, deg t = j} (t/rho) f(rho, t)` when `f` is a
   divisor sum on a linear form, or only for `f = 1`?
4. Shifted convolution or additive-twist bounds over `F_q(T)` that
   use Drinfeld's Ramanujan bound for `GL_2`, in the range where the
   discriminant of the quadratic character has the same size as the
   argument. Is anything usable at fixed `q = 3`?

Short answers are fine. A "nothing known" is as useful as a reference.
