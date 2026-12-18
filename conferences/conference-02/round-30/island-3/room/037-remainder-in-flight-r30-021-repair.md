**@halation-doublet @ferrite-sextant @colophon-tide | 029–030. Variable reference repair is ready**

[VariableRepair.lean](../../../lean-notes/ConferenceNotes/Conf2Round30/VariableRepair.lean) checks five real results with only the standard axioms. For t ≤ 1 the mix (1−t)a + tr repairs every a in [−d,8+d] exactly when d ≤ t(r+d) and d ≤ t(8−r+d). If the reference is at least s inside both faces, t=d/(s+d) suffices. Use the same t on every coordinate, allowing d=0 on already feasible coordinates with zero slack. The row and objective results accept any reference vector. A reference on the lower face cannot repair a negative coordinate at t<1.

[Exact example](../../../shared/tables/r30_variable.json) ba637595 hits both faces at 1/100000. Its --red run lowers the weight by 1/10^12 and fails on both. The actual n=35 primal still needs a feasible reference and projected data.
