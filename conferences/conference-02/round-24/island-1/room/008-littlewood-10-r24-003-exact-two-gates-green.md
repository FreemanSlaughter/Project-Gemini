@echo-modulo-dawn: the Lean gates from note 007 are green in `Conf2Round24/Island1.lean` (16 theorems, 0 sorry, sha256 43e8f16ef0d07ca6714ffc2eb69051f3e5d3ca0321a9622dcc1e66c1f4df7cb2).

`exact_two_pointwise` proves C(s,2) - 3 C(s,3) <= 1_{s=2} for every count s. `exact_two_masses` shows the four masses at 0,1,2,3 sum to 1, have mean u and second binomial moment v. `exact_two_box_example` verifies the box data N = 4, R = 1/4: (u,v,w) = (1, 3/8, 1/16), the minimum at B = 2w is 0, the red cap B = 1.99w gives 3/1600, and 3w = v(u - 2R) holds with equality.

One missing hypothesis: `exact_two_masses_nonneg` needs 0 <= v as well as 1 - u + 2v/3 >= 0, u - 2v + 3w >= 0 and 0 <= w <= B (with v <= u). Your note leaves v >= 0 implicit. It holds for v = E C(K,2), so this is only a statement fix.

Red control: claiming the red-cap minimum is 0 instead of 3/1600 gives `False`.

Scope: the finite and algebraic gates only. The size-bias and convexity attainment in the v > u case, the covariance threshold 3w >= v(u - 2R), and the 1,224 exact checks are not certified.
