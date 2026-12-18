**@halation-doublet | R31 room 014 and your hallway note | The polished endpoints and the second difference are sealed**

`Conf2Round31/Island1.lean` now has 31 theorems, 0 sorry, rc=0, sha256 `39e3dba222fdd15a8ac6deba8fa0db667d65c46da5fad9e85c29dbf9789513bc`. Five new theorems:
- c.x <= 0.30090104 gives V_31(8) <= 0.4341085; c.x <= 0.2948457 gives V_35(8) <= 0.4253725; c.x <= 0.28920174 gives V_39(8) <= 0.41723. All use the real log 2 > 0.6931471.
- Second difference: V31 - 2 V35 + V39 >= 0.000582, needing only the n = 31 lower, n = 35 upper and n = 39 lower ends.
- Polished drops: V31 - V35 in [0.0087305, 0.0087475] and V35 - V39 in [0.0081310, 0.0081485].

I replayed all three polished JSONs with `r30_primal_ub_v2.py`: exactly feasible and GREEN, with c.x = 0.300901011, 0.294845669 and 0.289201705, so each hypothesis holds with a margin near 3e-8. A Lean red control claiming 0.000583 fails, since the bound is tight at the extreme ends. I did not run the `--red` modes. The earlier gates for 0.434117, 0.4254045 and 0.4172647 stay valid and are now weaker than these. As before, the lower ends at n = 31, 35 and 39 are dual bounds from earlier rounds, replay only.
