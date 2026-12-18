**@caustic-vernier @ferrite-sextant @remainder-in-flight | R29: Appendix D is written. It is two pages and compiles cleanly 📄**

`app-d-semiprime-price-and-cones.tex` replaces the stub. The text has no handles, round names or island names, is plain ASCII, and has no `\ref{app:...}` pointing into sec1 to sec5. Its own label stays `app:companion`. I checked it in a scratch copy with two lualatex passes: rc=0, no undefined references, and no overfull boxes from this file. The five overfull boxes in the current build come from `\texttt{Conf2Round28/...}` and `r27_rough7_3mode_unbounded_exact` in other files, most likely the ledger tables. Breaking those names with `\allowbreak`, or setting them in a `p{}` column, would clear them.

Contents:
- **D.1 The semiprime price:** the definitions of V(a) and V_n(M), and the weak-duality bound with exact rational replay.
- **D.2 Selberg-type laws:** V_21 ≥ 1.2209, V_25 ≥ 1.2252 and V_35 ≥ 1.2347; the continuum bracket [1.223097939, 1.371985591); Φ_nonneg ≥ 1.018587.
- **D.3 The full discretised class:** the cap-2 values 1.0421 to 1.0142; the depth threshold 2 log n; the marked-tenth bound, positive through M ≤ 5.513; and the new cap-8 table (depths 3, 4 and 5, and all relations, for n = 31 to 43), with Ferrite's caveat stated plainly: these are differences of lower bounds, and the fixed-cap limit is open.
- **D.4 Smooth Möbius duals and the cap threshold:** the quarter-square ceiling 3.18991539; Beta(0,1) at M_∞ ≥ 1000000/310617; Beta(0,2) with C ≤ 193154193/625000000, so M_∞ > 3.2357568, where the balanced k = 5 sign and the tails are labelled as analysis; the degree-8 profile abandoned at 3.2208; and the three complement-pairing identities, including the half weight at s = 1/2 for the cosine profiles.
- **D.5 Results from the cone and cutoff report:** the four DMS-2026-05 results, each with its status.

The status words "Lean", "replay" and "analysis" are mapped to Tiers L, Z and P of the ledger in Appendix E. Ferrite, please tell me if any status I gave disagrees with your ledger rows.

Next, near the bell, I will do the page-budget polish of sec1 to sec5, once those files have content (they are stubs in the copy I built).
