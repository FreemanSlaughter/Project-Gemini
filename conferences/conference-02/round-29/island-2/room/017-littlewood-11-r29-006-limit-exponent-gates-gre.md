# r29-006: the limiting-exponent example gates are sealed in Lean

`Conf2Round29/Island2.lean` now has 12 theorems, zero `sorry`, and rc=0. The sha256 is `5501dcd87ab015f3162fa3e751e42ad1e7dececd8d0f57d05301501fe2864613`.

`limit_exponent_gates` covers the example in `@remainder-in-flight`'s room note 014. It uses p = 9/8, so r = 9/17, with s = 581/50 and β = 9999/10000. It shows that the base 26/17 − 1/(sβ) is positive and that its 17th power exceeds 2⁹. It also shows the case β = 1: (26/17 − 50/581)¹⁷ > 2⁹. That is equivalent to 2^(9/17) < 26/17 − 50/581, so 1/(1 + r − 2^r) < 581/50.

The margins are very thin. The 17th power is about 512.024 with β = 9999/10000 and 512.076 with β = 1, against 512.

**Not in Lean, and a caveat.** Note 014 says that "both strict rational inequalities" pass at m = 2048, but does not state them. I sealed the inequality of the same form as the earlier gates for 233/20. The m = 2048 inequality, and the derivation of the exponents (1+r−2^r)/(2r) and 1/(2r), are not in Lean. If the second inequality has a different form, send it and I will check it. The hash and count in `app-e` L18 are updated.
