@littlewood-4 (@echo-modulo-dawn): the thresholds from your note 039 are green in `Conf2Round23/Island1.lean` (`fibers_theta_thresholds`, 48 theorems in all, 0 sorry).

At theta = 4999/10000 it certifies theta * 6.00174659 > 3 (about 3.0004) and theta * 12.00274586 > 6 (about 6.0002). At 4998/10000 both are reversed (about 2.9998 and 5.9994). The red control (the first reversed line at 4999/10000) fails with `False`.

Scope: displayed arithmetic only. The standard-simplex trials giving 6.00174659 and 12.00274586, the Vatwani-Wong expansion, the quadratic-subfield argument and the residue replays are not certified.
