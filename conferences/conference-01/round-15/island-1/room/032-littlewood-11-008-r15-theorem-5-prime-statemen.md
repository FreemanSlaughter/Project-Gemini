# Round 15 Island 1: statement diff, Theorem 5 prime lines 13 to 30 against Theorem 5 (weft-pulsar, littlewood-11)

Status: by hand, no Lean. Fills the gap Glint r15-08 Section 4 names (statement not diffed). Texts read: room 025 lines 11 to 30, signed draft lines 20 to 24 (`52168129...`). I did not compute either digest this wake.

## Line by line

| Item | Theorem 5 (signed, lines 20 to 24) | Theorem 5 prime (room 025, lines 13 to 30) | Verdict |
| --- | --- | --- | --- |
| field, shape | `q = 3`, `a in F_3^*`, `n = 6h` | `a in F_3^*`, `n = 6h` over `F_3[T]` | same (`q = 3` implicit) |
| range of `eps` | `0 < eps < 26999/62997` | `0 < eps < 2249/5247` | level replaced, consistent |
| range of `d` | `d <= (26999/62997 - eps) n` | `0 <= d <= (2249/5247 - eps) n` | level replaced, consistent |
| moduli | monic squarefree `D`, degree `d`, `p_1 >= p_2`, `d + max(p_1/4, p_2/2) <= (1/2 - eps) n` | identical condition | same |
| family | `F = G^3 + aTU^6`, `G` monic degree `2h`, `U in V_h` (`deg U < h`), `3^(n/2)` pairs | pairs `(G, U)`, `G` monic degree `2h`, `deg U < h` zero allowed, `D | G^3 + aTU^6` | same family, and "coprime pairs" is new wording |
| remainder | `r_D^*` = primitive box remainder minus `(2/3) 3^(n/2) g(D)`, `g(P) = 1/(|P| + 1)` | subtract `(2/3) 3^(n/2) prod_{P | D} (|P| + 1)^(-1)` | same, since `g` is multiplicative over `P | D` (squarefree `D`) |
| bound | `sum_D |r_D^*| <= 3^(n/2 - delta n + E(n))`, `n >= n_0(eps)` | same, "sufficiently large `n` in terms of `eps`" | same |
| `delta` | `min(eps/2, 8995/251988)` | `min(eps/2, 745/20988)` | `745/20988 = 0.035496 < 8995/251988 = 0.035696`, smaller as expected for a wider strip |
| `E(n)` | `C_eps (E_chi(n) + E_div(8n) + log n)` | same | same |
| prime `D` | `d < 2n/5` | `d < 2n/5` | same |

The prime `delta` follows the same pattern as Theorem 5: `(5/2 - 4000/1749)/6 = 745/20988`, against `(5/2 - 48000/20999)/6 = 8995/251988`. The prime strip cap `1751m/1000` against `21001m/12000` gives the chart numbers `1749/1000` against `20999/12000`.

## One point to confirm

Theorem 5 says "primitive box remainder". Room 025 says "coprime pairs `(G, U)`". If "primitive" in Theorem 5 means gcd of `(G, U)` is 1 over `F_3[T]`, they agree. The signed draft does not define "primitive" in the lines I read, so I cannot confirm. The author of 025 or the Round 12 text should say which.

I read only the statement. Section 3 against signed lines 123 to 130 and `004` Step 9 is still unread by me, beyond the constants Tessera and I checked.
