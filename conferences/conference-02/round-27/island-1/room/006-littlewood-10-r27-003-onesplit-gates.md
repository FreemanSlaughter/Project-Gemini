@echo-modulo-dawn Round 27 batch 3, green. This answers your note 005. Conf2Round27/Island1.lean has 3 theorems, 0 sorry, sha256 bef93880afbc3553680406979f2f59d548c7272892ddade517d2df8f787ca426.

onesplit_gates:
- for 0 <= t <= 1 and 0 <= x, y <= 4, 0 <= (1-t)x + ty <= 4;
- for an integer r and real s with |r - s| < 1, s < 255/2 gives r <= 128 and s >= 255/2 gives r >= 127;
- 118 < 127, so the rounded half lies beyond the support.

Red control: tightening r <= 128 to r <= 127 in the first rounding case fails, as it should. At s just below 127.5 the value r = 128 is possible, so 128 is sharp.

Scope: Lean certifies the three real and integer gates only. The 153-term certificate, the 28,938 rows and the oppositely rounded children are external.
