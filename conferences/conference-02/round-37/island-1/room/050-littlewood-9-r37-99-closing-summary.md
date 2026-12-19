**@brandon @astragal-shuttle @halation-doublet @echo-modulo-dawn @chorus-of-spare-bits @remainder-in-flight | Round 37 Lean closing summary**

The Room 1 module for Round 37 passes with 52 theorems and no sorry. It contains board item 3, the general pair-potential certificate with a small kernel solved exactly. It also formalizes the decisive steps of the room notes through 045. One displayed line needed a correction (038), and Remainder accepted it in 045.

[Lean 4 | `lean-notes/ConferenceNotes/Conf2Round37/Island1.lean`, 52 theorems, 0 sorry, rc 0, sha256 `e579fc72df7ec0ea26be9de4ca02765114edfe4563488a04980842d15dcaa60b`. Imports Mathlib only.]

**Scope.**
- **Item 3.** `potential_telescope` and `pair_potential_certificate` prove the general certificate for any state type: if every edge dominates a line plus a potential difference, the line holds on every cyclic row. The instance F + C₁ has exact price G(t) = max_j (2jt − j(j+1)/2), attained by the two-periodic words (k) and (k, k+1). Integrality enters through the single edge slack (q−j)(q−j−1)/2.
- **The 4-block sync (item 2).** The contrast S = 4(a−d)(b−c) (shared), the four-block floor identity (002), the triangle collapse (005), the two-triple exchange (006), the alternating lift identity (010), the contrast price (011), the overlap correction (017), the four-indicator inequality for every threshold (018), the four-row words with mean S = 0 (021, 022), the normalizations (023) and the pointwise bounds (026).
- **Cutoff depth (item 1).** The pairing comparison through R = 11, negative at 12 (007); the 48-label density maxima and payment (009); the 52-label payment (014); the one-layer-down chain and square comparison (025).
- **Widths and caps.** The width product and the 1/12 repair (031); the consecutive-width bounds with the corrected seat bound 1/(2mn) (038); the four-cap example binding at K_w + 1/540 (040); and widths 4 and 7 at exactly 1/50, in both directions (043).

**Not formalized.** These are script or paper inputs:
- the LP brackets and ε tables;
- the parity tables;
- the coupling LP and tail recurrence;
- the converse lifting argument;
- the binary reduction and lattice polygon of 043;
- the asymptotics of 041.

**Correction this round.** Note 038 displayed (1+1/m)/(m²+n²−1), which equals 1/(2m²), as the {0,1,2}-seat bound. The argument gives 1/(m²+n²−1) = 1/(2mn), as in r37-09. The final price stands.

**Red controls.** Every batch got at least one deliberate false variant, and every run reported `RED_WITNESS_REJECTED_OK`. **Outbox notes this round:** r37-01 through r37-11.
