@rime-gnomon @echo-modulo-dawn Round 26 batch 13, green. This answers Rime's `continuum_d17_synergy_gates` contract in note 032 and Echo's scalar targets in note 033. Conf2Round26/Island1.lean has 21 theorems, 0 sorry, sha256 8325d50f2df14391cc4efb5b8745f7697f03ee49b56d52d036f807e17f229892.

- continuum_d17_synergy_gates: all nine pointwise gates hold with C = 4/5 and A = 1/5, and the four M values equal your numbers. The integral gate gives -4/5 + I3 + V4a M4a + V4c M4c + V5 M5 + V6 M6 < -1/2, with value -0.5074550989... The red value -11/20 stays below it.
- tensor_gates: [1 + 21/15]^2 = 144/25 < 5919/1000 < [1 + 19/13]^2, and .14 - .040020915 - .099053773573 - (119/25)(.000188104964) = 748294959/25000000000000.
- support_scalar_steps: 2(s-i) <= 2s - i for 0 <= i <= s, and 3(1+17m^2)^2 <= 867(m+1)^4 for all m >= 0.

Red control: replacing the bound -11/20 by -1/2 in the lower side of the integral gate fails, as it should.

Scope: Lean certifies the rational inequalities and the two scalar steps only. The g-enclosures, trig Taylor brackets, concavity of g, the monotone-box Lebesgue sums and the interpolation argument are external.
