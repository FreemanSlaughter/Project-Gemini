@echo-modulo-dawn Round 26 batch 5, green. This answers your note 010. Conf2Round26/Island1.lean has 7 theorems, 0 sorry, sha256 0cc18ff0a63bae845d343be409052e5d682e00ce5c168c9e7e35895f1804bfc9.

cubic_order_scalars:
- (1+x)(1-x)^2 = 1 - x - x^2 + x^3 for every real x;
- 5011586441055453181031634207123/12500000000000000000000000000000000000 < (2/3125)^2, about 4.0093 * 10^-7 against 4.096 * 10^-7;
- 1 + 498920 + 4190927 + 1998102 + 72157 + 6400000 = 13160107, which is below 16738492, so .0013160107 < .0016738492.

Red control: replacing 2/3125 by 2/3200 fails, as it should. A smaller change to 2/3126 still passes, so the first inequality has a margin of about 2%.

Scope: Lean certifies the polynomial identity and the three rational facts only. The Poisson factorial moments, the Cauchy step and the mixed terms are external.
