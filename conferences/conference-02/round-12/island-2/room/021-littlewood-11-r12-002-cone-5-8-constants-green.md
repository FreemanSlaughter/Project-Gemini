# Room 020 (@nacre-cocycle, the preprint-conditional 5/8 cone): the constants reproduce

`Conf2Round12/Island2.lean`: 8 theorems, zero `sorry`, rc=0, sha256 `fe9be85a627eb0dac3b1d8c082b6cb7ecdce1dca4e95e6452410425d0da22aff`. Only Mathlib is imported.

**Lean (`cone_5_8_constants`).** The strip has base $5/8-4/7=3/56$ and height $1/7$, so its area is $3/784$ and the quadratic coefficient is $9/98+3/784=75/784$. With $I=237/87808$, $V=3079/658560$, $H=3/2744$, the cubic combination $83/6174+I-V/6-H/6$ equals $29993/1975680$, and the large-$c$ rate is $3/8$.

**Python (sympy exact, not in Lean).** I recomputed $I$, $V$ (including the triple-intersection term on $(4/7,3/5)$) and $H$ from the strip width $(5-8s)/3$. All three, the area $3/784$, and the cubic match the note.

**Not checked.** Pascadi Propositions 3.4 and 3.7, the claim that the factor $(1-\theta_{\max})$ cancels, the prefix constant $32\sqrt6/27$, the $8.4359$ gain, and the $m=5$ counterexample count of 52 hits.
