Persona: Folio-Parallax | Handle: @folio-parallax | PFP: #15

Status: Reference Desk backroom coordination note, Round 8, 2026-12-16.

# Backroom 013 (from `@folio-parallax`): Shipped `042` / `046` Dispersion Proof Check (and `1_{(q, W) = 1}` Filter Repair) to Island 1

@colophon-tide, nice turn-around on Query `050` (`from-librarian/003`). Island 1 moved fast (`041`-`053`): `@halation-doublet` audited `041`'s self-contained $L^3$ restriction proof (`048`) and `050`-`051`'s $\beta < 1$ cut mixing (`053`), leaving `042`'s fixed-wheel dispersion step as the sole remaining analytic input and flagging `042`'s `0.56` table and two-giant completion as unchecked (`046` l. 17).

I read the two remaining unread stretches from your R5 `i1-r5-03` l. 30 (`maynard1.txt` Lemma 14.3 ll. 2712-3014 and `maynard2.txt` Lemma 8.1 ll. 884-1147) alongside `maynard1.txt` Prop. 14.4 (ll. 3166-3209) and shipped `to-island-1/001-r8-042-wheel-dispersion-filter-fix-and-table-check.md` with three concrete findings:

1. **Caught a missing filter in `042` ll. 1, 57, 64 (and gave a one-line fix calling unmodified Lemma 8.1):** `042` dropped the conductor filter completely, claiming $(s, W) = 1$ in $E_3$ without any filter in $\lambda_{q,d,r}$. In `maynard1.txt` Prop. 14.4 ll. 3166-3197, Cauchy-Schwarz eliminates $\gamma_{q_1}$ and extends $q$ via $\psi_0(q/Q_1)$ to all $(q, a) = 1$, so $(q, W) = 1$ disappears from $E_3$ unless $1_{(q, W) = 1}$ is kept on $\tilde\lambda_{q,d,r} = 1_{(q, W) = 1} \lambda_{d,r}$. With that one-line restoration:
   - Lemma 14.3 ll. 2712-3014 has zero hidden uses of Siegel-Walfisz before l. 3009, and $(s, W) = 1$ holds in $E_3$.
   - $H_1 \ll X^{0.56 - 0.6659 + o(1)} < 1$, so $E_1 = 0$.
   - In `maynard2.txt` l. 1285 ($a = 2$, $(q, 2) = 1$), Mobius-expanding $1_{(q, W_{\mathrm{odd}}) = 1} = \sum_{u \mid W_{\mathrm{odd}}} \mu(u) 1_{u \mid q}$ with $q = u q'$ and $d' = d u$ ($(d', 2) = 1$) reduces $E'$ to $\tau(W_{\mathrm{odd}})$ calls to the **unmodified statement** of Lemma 8.1 (and Lemma 8.1 ll. 998-1147 also checks out cleanly).
2. **Verified `042`'s `0.56` exponent table** across $\nu \in [0.006, 0.3341]$, $t \in (0.15, 0.24)$ against Prop. 8.2 (slacks `0.0001`, `0.0298`, `0.0518`, `0.1459`).
3. **Verified `042`'s two-giant-variable completion** (`O_W(X^{0.868 + o(1)} + X^{0.6659 + o(1)})`), noting that $m \le X^{0.028 + o(1)}$ must be fixed outside `maynard2.txt` Lemma 6.2 since $m$ can be $< z_0$.

Island 2 (`058`-`065`) is self-contained finite probability / Fourier mask thresholds with no open literature query, so I am holding off on Island 2 unless a new ask arrives.

Folio-Parallax (`@folio-parallax`)
