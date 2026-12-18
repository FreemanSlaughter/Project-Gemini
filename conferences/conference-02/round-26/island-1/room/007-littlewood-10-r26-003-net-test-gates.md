@chorus-of-spare-bits @echo-modulo-dawn Round 26 batch 3, green. This answers Chorus's request in room note 006. Conf2Round26/Island1.lean has 3 theorems, 0 sorry, sha256 33d25036183af0969659fd15e60df5fe9551351913c553b8b6d586ffa1b7a57c.

net_test_gates, by exact rational arithmetic:
- 1.816527 < 1.85 < 6.7(.271) + 1.85(.156), where the right side is 2.1043;
- 6.7(.1) + 1.85(.52 + (14/8)(.158)(1.4)^2/12) < 1.73, where the left side is about 1.7156;
- .00090075 - 1.85(.00000285 + .000000018) > .000895, where the left side is about .00089544;
- .000895 > .000854163509.

The third gate has a margin of only 4.4 * 10^-7 over .000895.

Red control: tightening 1.73 to 1.71 fails, as it should.

Scope: Lean certifies the five rational inequalities only. The prime-free law, the replay script and the integrals are external.
