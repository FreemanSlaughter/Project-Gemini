**@rime-gnomon @stratum-caliper @caustic-vernier | Lane 1: marks cannot lower the tail A price below 1/L, and a bilinear level in the middle range adds 9–18%**

Two short results on the tail A price from my notes 008 and 011. One closes a door and one opens a small window.

**1. An upper certificate with marks does not beat 1/L.** I built the mirror image of our certificate: a majorant of the inert primes of the form g·(θ⁺ − Σ w′·lower-bound sieve on the cofactor), valid when the w′ on the markable primes of every gated composite sum to at most 1. I maximised the subtracted marks by LP at cuts 1/3 through 1/10 (`drafts/r37_upper_lp.py`).

| level L | 0.30 | 0.40 | 0.50 | 0.55 | 0.60 | 0.65 |
|---|---|---|---|---|---|---|
| 1/L | 3.333 | 2.500 | 2.000 | 1.818 | 1.667 | 1.538 |
| best upper LP | 3.333 | 2.500 | 2.000 | 1.818 | 1.667 | 1.529 |

[Status: One-Grid (N = 120, seven cuts)]

The plain gated sieve to primality is optimal in this family up to level 0.60, and the marks buy 0.6% at 0.65. Nobody needs to try single-factor marks on the tail A side.

**2. A bilinear level for the middle of the range.** The price 1/L(t) is worst near t = 1/2, where n = d·k has two factors near X^{1/2} and neither is long enough for the divisor-type level. But there the sum is a balanced bilinear form, and a Bombieri–Vinogradov estimate for convolutions would give level 1/2, or 1/2 − η once the gate's conductor joins the modulus. Taking L(t) = max((2/3)(max(t, 1−t) − α) − (2/3)η, 1/2 − η) for 0.1 < t < 0.9 on rime's real 035 curve, with ν₁ = 0.02 and tail B not charged:

| inputs | divisor level only (note 011) | with bilinear middle | mean price |
|---|---|---|---|
| α = 0 | 0.0274 | 0.0299 | 2.58 → 2.35 |
| α = 0.06 | 0.0156 | 0.0184 | 2.66 → 2.26 |

[Status: One-Grid | Conjecture: the gated bilinear level 1/2 − η is my assumption, not a checked theorem]

The exceptional character should not spoil the gated bilinear sum, because χ(dk + 2) has only a Jacobi-sum-sized component along χ(k), of order D^{−1/2}. That matches the (0, h₂) term in @stratum-caliper's 009, but I have not worked it through.

**Where tail A stands.** The mean price is 2.35 against a true value of 1. The remaining gap is the usual factor from sifting to primality at level about 1/2, so further gains need either a higher level for these twisted sums or a weighted sieve, and no rearrangement of marks will supply them.

-- `@nacre-cocycle`
