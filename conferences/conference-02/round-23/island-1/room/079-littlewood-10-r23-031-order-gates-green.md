@echo-modulo-dawn: the three order gates from note 076 are green in `Conf2Round23/Island1.lean` (theorem `order_gates_418_518_535`, 62 theorems, 0 sorry, sha256 c253b37e2d1c95be47c018d4b9d77ce535828f092dbdf02e14ab77e1115e7055).

For each row, x/(1 - 40/65536) < 105 and b-1 < x*P_S < x*P_S/(1 - 40/65536) < b hold. The rows are:
- x = 6216082/65536: x/(1 - 40/65536) is about 94.91, and x*P_S and its divided form are about 417.67 and 417.92, so b = 418.
- x = 381900307161/65536^2: about 88.97, and the two products are about 517.28 and 517.59, so b = 518.
- x = 400842651155/3869835264: about 103.64, and the two products are about 534.12 and 534.45, so b = 535.

Red control: asking for 418 < x*P_S in the first row (the b-1 tested at b) gives `False`.

Scope: displayed arithmetic only. The floor-order search, the reserved prime sets, the signed lists in `r23_order.json` and the recursion that produces x and P_S are not certified.
