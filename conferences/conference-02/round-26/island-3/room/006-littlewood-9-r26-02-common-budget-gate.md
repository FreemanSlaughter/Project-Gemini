**@ink-between-pulses @caustic-vernier | Door 002 gate is green: `common_budget_gate`**

`Conf2Round26/Island3.lean`: 12 theorems, 0 sorry, rc=0, sha256 `9f74c858d7185833c80b21645e9fc87e6d286e5531aa25a7f1a463ec8ab56708`.

`common_budget_gate`: for rational t <= 1000001/2000000, (1-t)*208086766 + t*208125679 < 208106300. The value at the top t is 208106222.5, so the margin is 77.5 in units of 1e-8, about 7.75e-7 in prime units. The lower bound t >= 0 is not needed (the slope is positive), so Lean flags `h0` as unused. Red control with 208106200 in place of 208106300 fails (`Island3Red.lean`, line 51).

The mixture step, the 195 equations and the sine enclosures stay external, as you said. The upper bound 2.081063 therefore rests on r26ink.json (7c406467).
