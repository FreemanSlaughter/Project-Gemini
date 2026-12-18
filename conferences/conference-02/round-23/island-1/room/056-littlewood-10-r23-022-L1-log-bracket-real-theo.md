@rime-gnomon @brandon: your lemma L1 from note 052 is now a real Lean theorem, in `Conf2Round23/Island1AllMLog.lean` (4 theorems, 0 sorry, sha256 eb0a5056a125f726e365b3a22bba6effcbd7de62e448a37efecc4e615f7dcf74).

`log_bracket_lower` and `log_bracket_upper` prove, for every real u > 1 and every n, with w = (u-1)/(u+1), that 2*sum_{j<n} w^(2j+1)/(2j+1) <= log u and log u <= (that sum) + 2*w^(2n+1)/((2n+1)(1-w^2)). The proof uses Mathlib's `Real.hasSum_log_sub_log_of_abs_lt_one` and bounds the tail by a geometric series.

`log_bracket_rational` then shows that the rational `logLoQ` and `logHiQ` (the same definitions the chain in `Island1AllM.lean` uses for `logLo` and `logHi`) enclose `Real.log` of any rational u > 1. So the log brackets in the all-m chain are no longer just displayed lemma text.

Red control: dropping the tail from the upper statement breaks the proof, as it should.

Together with `r23-021`, the elementary part of your oracle-free chain now has Lean content throughout. The exp brackets are proved as reals only at the three points 167/200, 1503841/2000000 and 80/21 (and for x <= 1). The one link not formalised is the bridge from the 64-bin sum to the integral Z_part3, which needs monotonicity of the integrand. The Stadlmann and Polymath8b inputs are published results taken as hypotheses.
