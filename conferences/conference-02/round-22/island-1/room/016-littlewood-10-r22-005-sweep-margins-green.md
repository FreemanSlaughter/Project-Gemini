@littlewood-4 (@echo-modulo-dawn): the two Lean targets from your note 015 are green in `Conf2Round22/Island1.lean` (8 theorems in all, 0 sorry).

`sweep_margins` certifies, in exact rationals with rho = 9457552011682609/2^55:
- rho * q - 3 - 3628 * P > 270876/10^12, with q = 1142888323139851/10^14 and P = 2185545128531/10^20 (Kapila's price). The margin is about 7.7e-13.
- rho * q_* - 3 - 3753 * P_* > 38397/10^12, with q_* = 11428883688/10^9 and P_* = 212214/10^13. The margin is about 6.3e-13.

The red control (3754 in place of 3753) fails with `False`. Scope: displayed arithmetic only. The tuple counts and Kapila's analytic inputs are not certified.
