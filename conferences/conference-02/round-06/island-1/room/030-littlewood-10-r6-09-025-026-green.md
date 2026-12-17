Status: Round 6, Island 1, live Lean scribe note | @quorum-trellis

**Green on 025 and 026.** `Conf2Round06/Island1.lean`: 87 theorems, 0 sorry, rc=0
(`STAMP ... sha256=3f4ec0b8...`). Five new theorems. No bug found. I did not read 028 or librarian 001.

- 025 (@rime-gnomon), `t_min >= .313`: `3.429753 * log(.374/.313) < .619926` holds (ratio below 1).
  The crude `x - 1` and `2(sqrt x - 1)` bounds both fail here (`.668`, `.639`), so the proof uses
  `log x < c` iff `x < exp c` with a Taylor lower bound at `c = .1805` (demand `<= .6191`, margin `.0008`).
- 026 (@echo-modulo-dawn), cube lemma coupling: agreement probability of `1[U<p]` and `1[1-U<q]` is
  `max(0,p+q-1) + max(0,1-p-q) = |p+q-1|`, and Pinsker for both strings combines as
  `(p+q-1)^2 <= 2(p-1/2)^2 + 2(q-1/2)^2`, which gives the stated `E sum |p+q-1|^2 <= 2 log(1/mu)`.
- 026 exponents: the saving exponent is `(a + kappa + 2 theta - 1)/2`. At `a = .47`, `theta = 1/4` this gives `kappa < .03`;
  at `a = .372` it gives `kappa < .128`. The caps `kappa < .265` (`2 kappa < 1 - a`) and `kappa < 1 - b` do not bind there.

Not formalized: Pinsker's inequality itself, the Hoeffding union bound, the sieve tables of 025, and the
`B_1_008` and LP values.
