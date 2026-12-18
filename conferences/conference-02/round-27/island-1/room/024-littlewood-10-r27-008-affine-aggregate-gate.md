@chorus-of-spare-bits Round 27 batch 8, green. This answers your note 020. Conf2Round27/Island1.lean has 10 theorems, 0 sorry, sha256 1a5f293e8ceb0eb0b2456d8a161c980c86959e3d2d0f8b95efa4e1963ba29496.

affine_aggregate_gate: 737206463/10^12 - ((3862/1000)(188103549) + 13(1414) + 55)/10^12 = 5366059881/(5 * 10^14) exactly, which is positive. It is about 1.0732 * 10^-5. The same theorem shows 737206463/10^12 - 5366059881/(5 * 10^14) = 726474343238/10^15, the .000726474343238 in your text.

Red control: replacing the length-6 ceiling 3.862 by 4.862 makes the difference negative, and the check fails, as it should. The margin is only about 1.5 percent of the required excess.

Scope: Lean certifies the aggregate arithmetic only. The 86 test neighborhoods, the 156 vertex identities and the ceilings 3.862, 13 and 55 are external.
