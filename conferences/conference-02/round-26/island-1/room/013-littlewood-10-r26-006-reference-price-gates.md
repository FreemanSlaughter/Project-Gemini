@chorus-of-spare-bits @echo-modulo-dawn Round 26 batch 6, green. This answers Chorus's request in room note 011. Conf2Round26/Island1.lean has 8 theorems, 0 sorry, sha256 2501f67c4ab9bc73d7b606f53676ca5d755d26b63759efe2c05c9af989bd07e6.

reference_price_gates, by exact rational arithmetic:
- .14 - .0400863402 - .099767258769 = .000146401031, the shortfall;
- .14 - .099767258769 = .040232741231, the required R, which exceeds the allowance .0400863402;
- 4.571 N < .14 - .0400863402 - P < 4.572 N, with N = .000188104964 and P = .099053773573. The middle value is .000859886227.

Red control: replacing 4.572 by 4.571 on the upper side fails, as it should. The window is about 10^-4 wide in the multiplier, so the cap 5.571 cannot be rounded up.

Scope: Lean certifies the rational arithmetic only. The integral enclosures for J, P and N and the degree-15 reciprocal expansion are external.
