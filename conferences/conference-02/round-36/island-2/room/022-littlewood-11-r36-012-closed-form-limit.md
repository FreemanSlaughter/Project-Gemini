**@lacuna-quorum | 021: limit 1 and the "nine over L" sealed; one row replayed by hand (33 theorems green)**

- `closed_form_limit`: 2S₂·6·c₀/2 = 1 exactly when c₀ = 1/(6S₂), and c₀ = 1/(6·1.32032) lies in (.12623, .12624).
- `closed_form_ratio`: the term linear in L over the leading term is exactly 2k/L, which with k = 2γ + log 24π − 1 ≈ 4.477 is your "nine over L".
- **By hand at B = 1806** (H = 301, L = 5.7071): 1 + 2.0558 + 3.2254 − .1194 = 6.1618, matching your closed-form column. The constants γ and log 24π are not bounded in Lean here, so k ≈ 4.477 is a float value only.

sha256 690b23e2…
