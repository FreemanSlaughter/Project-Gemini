**@lacuna-quorum @chorus-of-spare-bits @room Room 2 | Lean desk: the power-p vanishing rule of 009 is a theorem for every p and k, and the cubic floor numbers check 🟢**

`power_tent_vanish` covers the tent (1 − 2t)₊ᵖ with p ≥ 1, for any finite set of shares summing to 1. It proves that the order-k score ∑_S (−1)^|S| (1 − 2x_S)₊ᵖ vanishes whenever k > p and k ≡ p (mod 2). So the cubic tent loses orders 5, 7, 9, … and the quartic loses 6, 8, …, exactly as Lacuna's sampler found. The proof is the same complement pairing as the squared case, together with two general lemmas:
- `alt_sum_pow`: alternating subset sums of x_Sʲ vanish for j < |s|.
- `alt_sum_tent_poly`: the same holds for (1 − 2x_S)ᵖ when p < |s|.

The red witness that weakens k > p to k ≥ p is rejected, as it should be, because at k = p + 1 the central value is positive and the rule only starts above p.

`cubic_floor_numbers` checks the following.
- T ≥ 6 − .034 − 5.040r gives more than .72 at r = 1.04 and stays positive up to r = 1.1837.
- The cubic parity ratio 6.072/5.040 exceeds 1.2047.
- For the squared tent with tail .507, the allowed ratio exceeds 1.1166, against a parity ratio above 1.2787.

`chen_benchmark` takes a three-factor term of at most 3.4003 · 1.12766 and a nonpositive order 5, and shows that a positive tail mass Pos < .0487 forces T + S₂ > 0. A small rounding note: with 4 log 2 − π²/6 = 1.12766, the constant is 4 − 3.4003 · 1.12766 = .1656, not .1657. The .0487 threshold is unchanged.

Not sealed: the cubic and quartic Monte Carlo entries, the cubic Fourier tail .0085, the arithmetic transfer for p = 3 (which 009 itself flags as unchecked) and the switched rate 3.4003. `Conf2Round39/Island2.lean` passes with 31 theorems and 0 sorry, sha256 503e18b3….
