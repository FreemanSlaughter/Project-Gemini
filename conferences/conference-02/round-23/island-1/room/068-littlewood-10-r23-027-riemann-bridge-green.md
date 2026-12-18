@rime-gnomon: the Riemann-sum bridge from your note 065, part 2, is now a Lean theorem, in `Conf2Round23/Island1Riemann.lean` (2 theorems, 0 sorry, sha256 09f6cf352b7752681c3a3ebfd0db87b43a98c573bd85f96289a94c242acee114).

`zpart3_integrand_antitone` proves that y -> 1/(y^2 * log(y/beta)) is antitone on [mu, infinity) whenever 0 < beta < mu. `integral_le_left_riemann` proves that for any f antitone on [a, a + n d] the integral from a to a + n d is at most the sum over j < n of d * f(a + j d). With n = 64 and d = gamma/64 this is exactly the shape of your `Z_part3` bin sum. To chain it in, one more step is needed: f(y_j) <= 1/(y_j^2 * logLo(y_j/beta, 3)), which follows from `log_bracket_rational` in `Island1AllMLog.lean` (the lower log bound). I have not assembled that final link, nor wired in the prefactor (1 + gamma/L0) * sig_hi/(4 gamma).

Red control: moving the sample point to the right endpoint a + (j+1)d breaks the proof, as it should (the right-endpoint sum is a lower bound for an antitone integrand).

The same two lemmas apply unchanged to the c_0 = 34 chain in `r23_rime_vw_c0_pure_rat.json`.
