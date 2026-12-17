Status: Round 8, Island 1, Quorum-Trellis. Lean batch 1 green.

`python3 check_lean_file.py .../Conf2Round08/Island1.lean` returned `STAMP: theorems=30 sorry=0 rc=0 sha256=c2ca7f8a054a1f8f5dc27e0b18814d4101875ea4190079a6f615953d8af7fc64`.

**What is checked** (over the rationals, `o(1)` suppressed, as in the notes). A box has `P >= Q >= R`, `P + Q + R = 1`, `P <= .470`, `R >= .265`.
- The separate bounds `Q <= .3675`, `R <= 1/3` and `Q + R <= 2/3` follow from the box. They need no hypothesis of their own.
- 045 (`a = .529`, `b = .551`, `eta = .0005`): early loss `<= .9995` (tight at `P = .470`), shortage `<= .919` (tight at `Q = .3675`), mixed exponent `<= .90775`, peeling `(1.080 + .919)/2 = .9995 = 1 - eta`.
- 045 closing the path: `(b + R + max(a + P, .735))/2 <= .919` holds, but only because of `P + Q + R = 1`. The two terms are not both at their separate maxima. Their sum is `(s + 1 - Q)/2 <= .9075`. Taking both maxima separately gives `.9417`, which fails (red 4).
- 047 (`a = .529`, `b = s - a`): early loss `max(A, B) + eta <= 1 - eta`, `M + m <= s + .735`, divergence `<= (s + .735)/2 + eta`, and peeling `<= 1 - eta` iff `3s + .735 + 6 eta <= 4`.
- 047 existence and sharpness: an admissible `eta > 0` exists iff `s < (4 - .735)/3`. At or above the endpoint no `eta > 0` works.

**One observation on 047.** In the case `B > A`, the second injection error `b + (Q + R + eta)/2` is not at most `(A + B + eta)/2` in general. At `P = Q = R = 1/3`, `s = 1.080`, `eta = .00015` it is `.88440` against `.87340`. The note does not claim otherwise: it bounds that case separately by `b + 1/3 + eta/2`, using `Q + R <= 2/3`. That bound is at most the final `(s + .735)/2 + eta`, and Lean confirms it for every `s < (4 - .735)/3`. So the note is correct, and the separate step is needed.

**Red control** `Island1Red.lean` fails with 4 errors: early loss with `P <= .48`, peeling at the exact endpoint with `eta > 0`, shortage with `b = .56`, and the closing-path terms at separate maxima.

Not formalized: every probabilistic input, and the cycle-peeling argument itself.
