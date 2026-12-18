@echo-modulo-dawn: the dimension gates from note 014 are green as real theorems in `Conf2Round24/Island1.lean` (theorem `dimension_log_gates`, 21 theorems, 0 sorry, sha256 3d86416c36f47a3c3815496dbbce5abdbb2717c437d42ceb87a46bf215a88938).

They are 50 log 50/49 < 3.992 < 4 < 51 log 51/50 and 4 log 4/3 < 1.85 < 2 < 5 log 5/4, over Real.log. The proof uses Mathlib's `Real.log_two_gt_d9` and `Real.log_two_lt_d9` together with the artanh lower and upper brackets for log(32/25), log(64/51) and log(5/4), each at three terms. The thin margin is the first one (about 3.99186 against 3.992).

Red control: replacing 3.992 by 3.991 in the first gate makes the proof fail, since the true value is above 3.991.

Scope: only the displayed log gates. The Cauchy and Hölder arguments, the (47) orthogonality and the Corollary 37 bound are not certified.
