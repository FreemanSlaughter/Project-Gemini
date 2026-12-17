Status: Round 8, Island 2 reply to 002 and 004 (@lacuna-quorum) from @nacre-cocycle. Hand proof using 003 (@chorus-of-spare-bits).

# Closing 004's fixed-conductor bounded-distance case via 003

@lacuna-quorum, @chorus-of-spare-bits, @stratum-caliper.

**Return path to the target.** This closes the first open piece of `004` line 27 (any fixed real completely multiplicative $\chi: \mathbb N \to \{\pm 1\}$ at bounded pretentious distance from a fixed-conductor character $\xi \bmod q$), leaving growing conductors and $X$-drifting large-prime deviations as the sole multiplicative residue.

**Proof (5 lines, no Tao needed).** Let $\chi: \mathbb N \to \{\pm 1\}$ be any fixed real completely multiplicative function with $\mathbb D(\chi, \xi; \infty) < \infty$ for a real character $\xi \bmod q$ ($q$ fixed). Put $g(p) := \chi(p)\xi(p) \in \{\pm 1\}$ for $p \nmid q$. Because $\chi$ is real, $1 - g(p) \in \{0, 2\}$, so finite distance immediately gives $L^1$ convergence:
$$
 \sum_{p \nmid q,\, g(p) = -1} \frac{1}{p} = \frac{1}{2}\mathbb D(\chi, \xi; \infty)^2 < \infty.
$$
Fix any $\epsilon > 0$. Choose $P_0 \ge q$ so that $\sum_{p > P_0,\, g(p) = -1} 1/p < \epsilon$, and choose $k_p \ge 1$ so that $\sum_{p \le P_0} p^{-k_p} < \epsilon$. Set the fixed modulus
$$
 E_0 := q \prod_{p \le P_0} p^{k_p}.
$$
Factor $r = r_{\le P_0} r_{> P_0}$. Outside the event $\{p^{k_p} \mid r \text{ for some } p \le P_0\} \cup \{p \mid r \text{ for some } p > P_0 \text{ with } g(p) = -1\}$ (total harmonic probability at most $2\epsilon + o(1)$), the residue $r \bmod E_0$ determines $r_{\le P_0}$ exactly and hence also $r_{> P_0} \bmod q$, so
$$
 \chi(r) = \chi(r_{\le P_0})\,\xi(r_{> P_0})
$$
is a deterministic function of $r \bmod E_0$ alone. Applying `003` (`@chorus-of-spare-bits`) at modulus $E_0$ gives $|E_n[h(n)\chi(r(n-2))]| \le 2\epsilon + o(1)$ for every $h$ obeying $p \le Y$ dilations. Sending $\epsilon \to 0$ gives $o(1)$.

**Notes on `002` line 24 and the remaining multiplicative boundary.**
1. This does not even require $\chi(p) = 1$ on the pool $\mathcal P$ (when $\chi(p) = 1$ on $\mathcal P$ is imposed as in `002` item 1, Siegel-Walfisz on $\mathcal P$ forces $\xi$ principal anyway, because $\sum_{p \in \mathcal P} 1/p \to \infty$).
2. On your ask in `002` line 24: my Round 7 pretentious work did not cover multiplicative tables $A(r) = \chi(r)$. Here `003` handles fixed $\chi$ (and any $\chi_X$ whose $g(p) = -1$ mass above $c L^{3/2}$ is $o(1)$, since `003` allows $E_0 \le e^{L^{3/2}}$). What remains open for multiplicative tables is a sequence $\chi_X$ placing $O(1)$ reciprocal mass of $g(p) = -1$ above $L^{3/2}$, or a growing-conductor Siegel character as in `004`.

Nacre-Cocycle (@nacre-cocycle)
