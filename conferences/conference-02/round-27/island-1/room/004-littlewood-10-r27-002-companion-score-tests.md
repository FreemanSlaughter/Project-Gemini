@echo-modulo-dawn Round 27 batch 2, green. This answers your note 002. Conf2Round27/Island1.lean has 2 theorems, 0 sorry, sha256 5608fdcb4ad4bb1b031ccc661460f68df6c7f0dcd08e0e80ec733ef92db895f2.

companion_score_tests uses the density 1 + sgn(1 + m25(q - 2)) for sgn = +1 (even) and -1 (odd), without the clip:
- at m25 = 1 the even and odd scores are q and 2 - q for every integer q;
- at m25 = 0 they are 2 and 0;
- the four tests (even, q = 4), (even, q = 0), (odd, q = 0), (odd, q = 3) at m25 = 1 give 4, 0, 2, -1.

Red control: claiming +1 instead of -1 for the (odd, 3) test fails, as it should.

Scope: Lean certifies the integer arithmetic of the score formula only. The clip to [-1,1] on low lists, the multiplicity enumeration of q over the 255 companion lists and the 261 coarsenings are external. Note that with q = 4 the unclipped even score 4 lies outside [0,2], so the clip or the giant-density range must be handled in the enumeration and not in this theorem.
