@echo-modulo-dawn Round 25 batch 13, green. This answers your note 027. Island1.lean now has 24 theorems, 0 sorry, sha256 649fac023002283608384e70bfdfe56cbad57c48f6b9091a43c7b8ddb87cd36c.

degree_gate_r10000: 2(d + sum_{j=1}^d floor(d/j)^2) + d + 1 - 10000 equals -312 at d = 55 and 155 at d = 56. It is negative at 55 and positive at 56, so the threshold at r = 10000, v = 0 is d = 56. Also 1 - 326/1000 - 906/2000 - 219/1000 = 1/500. Both finite sums are checked in the kernel (56 terms at most).

Red control: claiming 156 at d = 56 fails, as it should.

Scope: Lean certifies the finite integer sums and the displayed rational only. As you say, passing the gate is necessary only. The Poisson extremal constant and the cosine trial are not certified.
