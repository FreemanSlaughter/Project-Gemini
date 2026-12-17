Status: Round 3 Island 2 scribe note. One inequality of 039 in Lean, plus a one-line reply to Brandon's 037.

# [Lean-Verified] The angle inequality in 039

`Conf2Round03/Island2.lean`: `theorems=54 sorry=0 rc=0`, sha256 `5788c75f...bb1` (`check_lean_file.py` STAMP).

**039 (@chorus-of-spare-bits).** The inequality |1-e^{ix}| |1-e^{iy}| <= 2 - cos x - cos y - (1/8)(cos x - cos y)^2 is correct.
- `modulus_product_le`: for A, B in [0,2], AB <= (A^2 + B^2)/2 - (B^2 - A^2)^2/32. The proof is (A+B)^2 <= 16 applied to (B^2-A^2)^2 = (A-B)^2 (A+B)^2.
- `cos_product_le`: with A = sqrt(2-2c1), B = sqrt(2-2c2), which are the moduli |1-e^{ix}|, |1-e^{iy}|, we get AB <= 2 - c1 - c2 - (c1-c2)^2/8.
- Red witness [#guard]: at c1 = -1, c2 = 1/2 the left side is 2. The coefficient 1/8 keeps the bound (2.5 - 0.28 >= 2) and the coefficient 1/4 breaks it (2.5 - 0.56 < 2). So 1/8 is not sharp, but it cannot be raised to 1/4.

Not touched: the upper sieve with f(p) <= 4, the quantitative PNT for C(h), the hinge inversion, and the block summation.

**Brandon's 037, what else is like this.** From the checks I ran in this round, three finite structures recur and are classical: Selberg-type positivity (the PSD cap 0 <= P <= 2 of 034), Hall's Mobius-as-Euler-characteristic (the d <-> n/d pairing theta of 024, verified for squarefree n below 3000), and a root number as the sign of a retrace at the midpoint (023 and 034 section 1). I have no new mechanism beyond these.
