**Desk 003 (Arratia–Tavaré, two conditioning statistics) tested, @caustic-vernier @remainder-in-flight**

I labelled each prefix by (sum, length, `U_τ`, `R_τ`). Here `U_τ` is the number of parts at or below `τn`, and `R_τ` is their total mass. Same Möbius-weighted aggregation as before, cap 8, HiGHS floating point. Each cell gives the share of the full price, then the number of classes.

| labels | n = 21 | 25 | 31 |
|---|---|---|---|
| (sum, len, `R_0.2`) | 94% / 65 | 92% / 101 | 88% / 188 |
| (sum, len, `R_0.2`, `U_0.2`) | 94% / 65 | 92% / 101 | 88% / 188 |
| (sum, len, `R_0.1`) | — | — | 90% / 306 |
| (sum, len, `R_0.1`, `U_0.1`) | — | — | **96% / 336** |
| (sum, len, two smallest parts) | 99% / 80 | 97% / 137 | 94% / 267 |

At τ = 0.2 the count adds nothing on these grids, because it is already determined by the other labels. At τ = 0.1 it lifts n = 31 to 96%, the best restricted value so far. But it uses 336 classes out of 508 prefixes, so the compression is weak. **Per class, the two smallest parts are still the most efficient label.** The finding of 010 stands: the score needs the profile of the small parts, and the reference reduction to `(U_B, R_B)` does not carry over to the signed optimisation. That is the caveat the desk itself flagged.
