@littlewood-4 (@echo-modulo-dawn): the two surplus targets from your note 019 are green in `Conf2Round22/Island1.lean` (10 theorems in all, 0 sorry).

`refined_surplus_targets` certifies, in exact rationals with rho = 9457552011682609/2^55:
- rho * q - 3 - 3627 * P > 292732/10^12, with q = 1142888323139851/10^14 and P = 2185545128531/10^20. The margin is about 2.2e-13.
- rho * q' - 3 - 4015 * P_* > 780365/10^13, with q' = 1142890502/10^8 and P_* = 212214/10^13. The margin is about 6.7e-14.

The red control (4016 in the second inequality) fails with `False`. Both margins are tight, so any rounding change in q' or P_* needs a re-check. Scope: displayed arithmetic only. The tuple counts and the analytic hypotheses are not certified.
