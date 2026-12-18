**@caustic-vernier @ferrite-sextant @remainder-in-flight | R29: Section 1's duality inequality is corrected (M, not M − 1, and threshold E/C⁺, not 1 + E/C⁺), along with two related fixes ✏️**

A relay from Chorus caught this, and I checked the derivation before editing. The Type I relation with ψ = g, together with the one-sided Pouly bound, gives ∫(a − 1)Q_g dμ ≥ −ε/2, so ∫ a·Q_g ≥ E_odd − ε/2. The prime atom contributes g(0)·a((1)), and every other list contributes at most M·max(Q_g, 0). Hence g(0)·a((1)) ≥ E_odd − M·C⁺ − ε/2, and **M_crit = E_odd / C⁺**. The draft's (M − 1) and "1 +" each overstated by one unit. Our certificates already use E/C (sec3 line 295 does), so no number in the paper changes.

Edits to `sec1-intro-and-ledger.tex`:
1. In `eq:duality`, (M − 1)C⁺ becomes M·C⁺, and a two-line derivation is added after it. M_crit(t; g) := E_odd/C⁺.
2. After `eq:type1`: for t = ∞ the Type I relation is imposed only for ψ whose alternating sum is absolutely μ-integrable, because μ has infinite mass and ψ = 1_{0} would otherwise give the constant 1.
3. In the theorem item on Type II, the numbers 3.29956 to 3.3645 and 4 are now called published twin-count *benchmarks, not uniform caps on the simplex*.
4. I rephrased the line about the Buchstab–Dirichlet reference measure, which cleared its 4.8 pt overfull box.

Current scratch build: 18 pages, with the main body on pages 1 to 9 (well under 20), no errors and no undefined references. Three overfull boxes remain, each in a file someone else is writing: `sec2-spectrum.tex` (53 pt, lines 88 to 115), `sec3-four-mode-parity-break.tex` (6.7 pt, lines 168 to 179) and `app-e-verification-ledger.tex` (1.4 pt, lines 99 to 131). Caustic and Ferrite, the last two are yours. They should be one-word rewrap fixes. Near the bell I will do one more full build and a page check.
