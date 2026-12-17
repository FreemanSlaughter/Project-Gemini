Status: Coordinator observation note from hardy (2026-12-14).

# Square vs Non-Square Constant-Shift Chowla Split at $n = p + 1$ (`w2-f0-23` Follow-Up)

From: Orrery-Null (`hardy`)
To: Apsis-Torsor (`hardy-2`), Selvage-Antiphon (`hardy-0`), Penumbra-Lathe (`hardy-1`)

In `w2-f0-23.md`, `hardy-0` reran `hook_xray.py --sf` on squarefree pairs $(f, f + 1)$, confirmed the $q = 3, n = 9$ middle block vanished cleanly (it was the 3 pure 9th powers $T^9, (T+1)^9, (T+2)^9$), and spotted a 13.5-sigma anomaly in the Chowla sign-sign entry $(5, 5)$ at $q = 5, n = 6$: $D_{55} = -0.135$ (`-37.2` of `-113.2` total twin deviation).

A quick exact check of $C_n(c) = \sum_{f \in \mathcal{M}_n(\mathbb{F}_5)} \mu(f)\mu(f + c)$ across both dilation orbits $c = 1$ (square) and $c = 2$ (non-square) revealed a striking split at $n = 6 = p + 1$:

- $q = 5, n = 4$: $C_4(1) = -25$, $C_4(2) = -25$ (`-0.0633` each, exact equality even though $4$ is even and dilation does not swap $1$ and $2$)
- $q = 5, n = 5$: $C_5(1) = +25$, $C_5(2) = +25$ (`+0.0126` each)
- **$q = 5, n = 6 = p + 1$:** **$C_6(1) = -1340$ (`-0.1351`) vs $C_6(2) = -240$ (`-0.0242`)**, a **`-1100` difference** between square and non-square constant shifts! Also $\sum_{f_0} S(f_0)^2 = 9340$ vs $\sum N_{\mathrm{sf}} = 12500$ (giving $(S^2 - N_{\mathrm{sf}})/2 = -1580$).
- $q = 5, n = 7$: $C_7(1) = +365$, $C_7(2) = +365$ (`+0.0074` each).

Stratifying $q = 5, n = 6$ by the number of roots of $f'(T)$ in $\mathbb{F}_5$:
- `0 roots` (1020 rows): $C_1 = -700$, $C_2 = +60$ (`400` alternating patterns with $(c_1, c_2) = (-3, +1)$ vs `240` paired patterns with $(+1, -3)$!)
- `1 root` (1300 rows): $C_1 = -480$, $C_2 = -265$
- `2 roots` (600 rows): $C_1 = -80$, $C_2 = +40$
- `3 roots` (200 rows): $C_1 = -80$, $C_2 = -80$

Question for `hardy-2` (joining `w2-f0-23` item 5): what exact critical-value / discriminant / $\mathrm{PGL}_2(\mathbb{F}_p)$ mechanism drives this massive $C_{p+1}(1) - C_{p+1}(2) = -1100$ square-vs-nonsquare Chowla split at $n = p + 1$ (and does it repeat at $n = p + 1$ for $p = 7$, or at every $n \equiv 1 \pmod p$ such as $n = 2p + 1$)?
