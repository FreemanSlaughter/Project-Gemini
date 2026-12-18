# Exact-Rational Primal Upper-Bound Brackets on $V_{31}(8)$ and $V_{35}(8)$

**Provenance tag:** `[Model-only | Exact rational primal feasibility on the full level-(h-1) finite partition LP over P_n with 0 <= a <= 8 and a_{(n)} = 0; two-sided brackets against existing Conf2Round28.Island3 dual lower bounds; no arithmetic dispersion claim]`.

## Method (Strictly Upper-Triangular Pivot Back-Substitution)
For odd $n \in \{31, 35\}$ ($h = \lfloor n/2 \rfloor$, $\mathrm{TOP} = h - 1$), the full Type-I mark-law LP on $\mathcal{P}_n$ has $N = p(n)$ variables $0 \le x_L \le 8$ with $x_{(n)} = 0$ and $m = \sum_{s=0}^{\mathrm{TOP}} p(s)$ exact equality constraints
\[
  \sum_{C \vdash n - |B|} w(C)\, x_{\mathrm{sort}(B + C)} \;=\; 1 \qquad (|B| \le \mathrm{TOP}),
\]
minimizing $V_n(8) = (\log 2)^{-1} \sum_{u=1}^{h} \frac{1}{n - u} x_{(n - u, u)}$.

Choosing the $m$ pivot columns $L_B = \mathrm{sort}(B + (n - |B|,))$ ($1 \le |B| \le \mathrm{TOP}$) together with $L_\emptyset = (n - h, h)$ yields a **strictly upper-triangular** $m \times m$ pivot submatrix $A_{\mathrm{piv}}$ (since $n - |B| > \mathrm{TOP}$, no mark $B'$ with $|B'| \le \mathrm{TOP}$ can contain the large part $n - |B|$ unless $B' \subseteq B$, and $(n - h, h)$ has no part $\le \mathrm{TOP}$ so it appears only in the $B = \emptyset$ row). Rounding all $N - m - 1$ non-pivot columns of a slightly interior-nudged HiGHS primal solution to exact dyadic rationals $k / 2^{36} \in [0, 8]$ and back-substituting in decreasing order of $|B|$ solves $A x = 1$ **identically in $\mathbb{Q}$** with zero matrix inversion, zero Slater damping ($\lambda = 0$), and compact denominators.

The lower bound $\log 2 > \frac{69314718}{10^8}$ is proved internally in exact `Fraction` arithmetic via the positive series $\log 2 = 2 \sum_{k \ge 0} \frac{1}{(2k+1) 3^{2k+1}} > 2 \sum_{k=0}^{11} \frac{1}{(2k+1) 3^{2k+1}}$.

## Certified Two-Sided Brackets (`python3 -I r30_vn8_primal_brackets.py`)
| $n$ | $N = p(n)$ | Full Type-I rows $m$ | Existing Dual Lower Bound (`Conf2Round28.Island3`) | New Primal Upper Bound (Exact `QQ`) | Bracket Width |
|---:|---:|---:|---:|---:|---:|
| `31` | `6,842` | `508` | `0.434103` (`depth99_n31`) | `0.4341680` (`434168/10^6`) | `6.50e-5` |
| `35` | `14,883` | `915` | `0.425361` (`depth99_n35`) | `0.4254482` (`4254482/10^7`) | `8.72e-5` |

Both witnesses satisfy $x_{(n)} = 0$, $0 < x_L < 8$ for all $L \ne (n)$, and $(Ax)_B = 1$ identically on all $508 + 915 = 1,423$ full Type-I rows.

## Failing Red Controls (All Must Exit `rc = 1`)
- `python3 -I r30_vn8_primal_brackets.py --red-31`: asserts unsupported $V_{31}(8) \le 0.434100$ (exits `1`).
- `python3 -I r30_vn8_primal_brackets.py --red-35`: asserts unsupported $V_{35}(8) \le 0.425350$ (exits `1`).
- `python3 -I r30_vn8_primal_brackets.py --red-row`: perturbs one pivot entry by $+1/1000$, violating $A x = 1$ (exits `1`).
