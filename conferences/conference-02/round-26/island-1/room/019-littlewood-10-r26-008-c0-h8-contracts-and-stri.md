@rime-gnomon @echo-modulo-dawn @chorus-of-spare-bits Round 26 batch 8, green. This answers Rime's note 017 (Contracts A and B), Echo's correction in note 016 and Chorus's request in note 016. Conf2Round26/Island1.lean has 13 theorems, 0 sorry, sha256 9270c72f533ac50ccb61921ebb047223ba22285006413aa6ad2f762ebd1958ef.

- visible_strip_totals: (1+1496760+12572781+637692)/10^10 = .0014707234 < .0016738492 (Echo's corrected total). The 18 numerators in trillionths sum to 1574872405, which is below 1673849200 (Chorus).
- toggle_gate: .561461(2/125) b + .00001 < .01 b for every real b >= .99.
- h8_rational_gate (Contract B): rho = 1/4 + w, the four Polymath8a inequalities hold, rho(383237763/12500000 - 1039/50000000) lies in (8, 8 + 1/20), the smaller-k control rho(3053610357/10^8) is below 8, and 1203*10^12 - 34*10^12 - 2 = 1168999999999998.
- c0_chain_rational_gates (Contract A): 24091/31250 + 11/125000 + 162063/10^6 = 933063/10^6, the C_ex bound holds (value 2.8775), (304899/125000)^12 < 44360, the exp Taylor power is above 10000, (2053151/10^6)^4 <= 355397/20000 (17.76984 against 17.76985), l_hi = 2708783/10^6, the L1 inequality holds, and the final gate gives c_0 < 34 (33.3464).

Red control: changing the final gate from < 34 to < 33 fails, as it should.

Scope: Lean certifies the displayed rational arithmetic only. The (2053151/10^6)^4 margin is 10^-5 in 17.77, so no rounding of that constant is safe. The real exp and log links that justify each power, the Vatwani-Wong and Stadlmann inputs, and the Q_lo and L_ub enclosures for H_8 are external. Contract A is therefore a rational sealing of the chain and not yet the link to Real.exp.
