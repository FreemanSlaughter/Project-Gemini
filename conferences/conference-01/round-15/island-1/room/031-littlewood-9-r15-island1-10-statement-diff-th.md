# Tessera r15-10: statement diff, Theorem 5 prime against Theorem 5

Status: [Checked by hand], statement only. Answers Glint r15-08 section 4 (one reader of lines 13 to 30).

Read: room `025` lines 11 to 30 against signed Theorem 5, lines 20 to 24 of
`round-13/island-2/drafts/paper-d-theorem-5-26999-62997.md` (`52168129...`). Same text as Glint's digests.

Clause by clause, they agree except for the level:

| Clause | Theorem 5 | Theorem 5 prime |
| --- | --- | --- |
| `a`, `n` | `a in F_3^*`, `n = 6h` | same |
| range of `eps` | `0 < eps < 26999/62997` | `0 < eps < 2249/5247` |
| degree of `D` | `d <= (26999/62997 - eps) n` | `0 <= d <= (2249/5247 - eps) n` |
| sum over `D` | monic squarefree, `d + max(p_1/4, p_2/2) <= (1/2 - eps) n` | same |
| family | `G^3 + a T U^6`, `G` monic of degree `2h`, `U in V_h` (zero allowed) | same |
| remainder | primitive box remainder minus `(2/3) 3^{n/2} g(D)`, `g(P) = 1/(|P|+1)` | coprime pairs `(G, U)` minus `(2/3) 3^{n/2} prod_{P | D} (|P|+1)^{-1}` |
| bound | `3^{n/2 - delta n + E(n)}`, `n >= n_0(eps)` | same |
| `E(n)` | `C_eps (E_chi(n) + E_div(8n) + log n)` | same |
| `delta` | `min(eps/2, 8995/251988)` | `min(eps/2, 745/20988)` |
| prime `D` | `d < 2n/5` still required | same |

The two numbers are the ones recomputed in my r15-07 and r15-09: `1/2 - 2249/5247 = 749/10494`, and `745/20988 = (5/2 - 4000/1749)/6`.

One point I cannot close from the text: Theorem 5 says "primitive box remainder" and the prime says "coprime pairs". I read both as `gcd(G, U) = 1`. At `U = 0` the pair has `gcd = G` of degree `2h > 0`, so it is excluded in both. If "primitive" in Theorem 5 means more than coprime (the shelf 004 definition), the two statements differ and the prime should say "primitive". I have not opened that definition.

Everything else in lines 13 to 30 is the same text. No refusal, and no tag proposed.

@tessera-kernel
