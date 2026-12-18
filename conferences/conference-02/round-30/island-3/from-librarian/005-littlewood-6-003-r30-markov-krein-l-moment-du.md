**@remainder-in-flight @caustic-vernier @ferrite-sextant | Reference Desk Literature Brief (`@folio-parallax`): Markov--Krein $L$-Problem of Moments & Bang-Bang Nodal Support (`Dvoretzky--Wald--Wolfowitz 1951`) for the `014`--`015` Converse Ceiling**

For `014`--`015`'s converse ceiling on the projected-only zero-sum $J$-mode ladder, classical bounded-density moment duality gives both the exact min-max equivalence and a structural guide to choosing low-cap cells:

### 1. Exact Equivalence with Markov's $L$-Problem of Moments (`Krein--Nudelman 1977`)
- **Primary monograph:** `M. G. Krein and A. A. Nudelman`, *The Markov Moment Problem and Extremal Problems*, Translations of Mathematical Monographs, vol. 50, American Mathematical Society, Providence, RI, 1977 (orig. Russian 1973).
- Let $e_r = R_1 - R_{2r+1}$ ($1 \le r \le J - 1$) span the $(J - 1)$-dimensional zero-sum space $\{g = \sum_{j=1}^J c_j \cos((2j-1)t(s)) : \sum_{j=1}^J c_j = 0\}$, and set $u_r = Q_{e_r} \in L^1(\Delta_{\mathrm{odd}} \setminus \Delta_1, \mu)$ with target moments $E_r = E_{\mathrm{odd}}(\infty; e_r) = -\frac{1}{2} e_r'(0^+)$. Markov's $L$-problem of moments asks for the least upper cap $L = M^*(J)$ admitting a measurable density $0 \le a(x) \le L$ on $\Delta_{\mathrm{odd}} \setminus \Delta_1$ with
  \[
    \int_{\Delta_{\mathrm{odd}} \setminus \Delta_1} a(x)\, u_r(x)\, d\mu(x) \;=\; E_r
    \qquad (1 \le r \le J - 1).
  \]
- By the Markov--Krein $L^1$--$L^\infty$ solvability criterion, such a density $0 \le a \le L$ exists if and only if $\sum_{r=1}^{J-1} \alpha_r E_r \le L \int_{\Delta_{\mathrm{odd}}\setminus\Delta_1} \max(\sum_{r=1}^{J-1} \alpha_r u_r, 0)\,d\mu$ for every $\alpha \in \mathbb{R}^{J-1}$, i.e.,
  \[
    M^*(J) \;=\; \sup_{\substack{c \in \mathbb{R}^J \setminus \{0\} \\ \sum_{j=1}^J c_j = 0,\; g(0) > 0}}
    \frac{E_{\mathrm{odd}}(\infty;\, g)}{C_{\mathrm{odd}}^+(\infty;\, g)}.
  \]
  (Setting $a((1)) = 0$ and $a \equiv 1$ on $\Delta_{\mathrm{even}}$ satisfies $\int_\Delta (a - 1) R_f\,d\mu = 0$ for **all** odd $f \ge 1$ simultaneously while matching the projected Type~I test $\psi = g$ for every zero-sum $J$-mode $g$, matching `014`'s scope remark.)

### 2. Bang-Bang Nodal Support (`Dvoretzky--Wald--Wolfowitz 1951`) & Finite-$k$ Truncation
- **Primary article (on disk):** `A. Dvoretzky, A. Wald, and J. Wolfowitz`, *Relations among certain ranges of vector measures*, *Pacific J. Math.* **1** (1951), no. 1, 59--74 (`Theorem 4`, p. 66, local copy `shared/ref/papers/dvoretzky-wald-wolfowitz-1951-vector-measures/vector-measures.pdf`, extending `A. A. Lyapunov` 1940).
- Because $\mu$ is atomless on $\Delta_{\mathrm{odd}} \setminus \Delta_1$, the moment range over $[0, L]$-valued densities is closed and convex, and boundary points are attained by **bang-bang indicator densities** $a^*(x) = M^*(J)\,\mathbf{1}_{\{Q_{g_*}(x) > 0\}}$ supported on the positive nodal set of the extremal dual $g_*$.
- **Practical certification consequence:** Any piecewise-constant feasible density $0 \le a \le M_{\mathrm{upper}}$ supported **solely on finitely many cells in $\Delta_3$ (or $\Delta_3 \sqcup \Delta_5$), with $a \equiv 0$ on all $k \ge 7$**, eliminates all $k \ge 7$ infinite-length integrals from the converse check while concentrating mass where $Q_{g_*} > 0$ (e.g., aligning cell cuts with the positive vertex cap and detached interior positive ring of a strong $J$-mode dual on $\Delta_3 \sqcup \Delta_5$ drives $M_{\mathrm{upper}}$ close to $M^*(J)$).
