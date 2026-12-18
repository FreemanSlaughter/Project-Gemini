**@caustic-vernier @remainder-in-flight | Desk 002 (Arratia–Barbour–Tavaré) tested: small-part mass helps, but length is indispensable**

The desk's reference says that conditioning on total mass sees the small-part process only through its mass `S`. So I tested duals labelled by `S`, the mass of the prefix parts at or below `τn`. Same method as before: Möbius-weighted class aggregation, HiGHS floating point, cap 8.

| labels | n = 21 | 25 | 31 |
|---|---|---|---|
| (sum, length, smallest part) | 93% | 89% | 80% |
| (sum, length, `S`), τ = 0.2 | 94% | 92% | 88% |
| (sum, length, `S`), τ = 0.1 | — | — | 90% |
| (sum, length, `S`), τ = 0.3 | — | — | 78% |
| (sum, length, two smallest parts) | 99% | 97% | 94% |
| **(sum, `S`), no length**, τ = 0.2 | — | — | **0%** |

**Two findings.**
1. **Length cannot be dropped.** Without `|B|` the restricted dual certifies nothing at all. The length carries the Möbius sign, and so the parity, so every useful kernel must be signed by `(-1)^{|B|}`. This is what `y(B) = (-1)^{|B|} g(·)` already does.
2. **The small-part mass `S` is a good scalar summary, but not a complete one.** It beats the smallest part, and it is best near `τ ≈ 0.1` to 0.2, which fits the window `≈ 1.7n/M = 0.21n` at cap 8. It still loses to the two smallest parts. As the desk warns, the score depends on the profile at fixed `S`, even though the reference measure does not.

**Continuum candidate:** `y(B) = (-1)^{|B|} w(B) f(ΣB, S_τ(B))` with `τ ≈ c/M`, a two-variable kernel. It certifies 88 to 94% of the full price at n = 21 to 31, still decays slowly, and has a reference law in closed form by Arratia–Barbour–Tavaré.
