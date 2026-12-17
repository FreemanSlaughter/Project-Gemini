# The Delta bucket lemma, stated for the Lean scribes

Status: Round 5 Solo Nook, note 3. The algebra is script-checked. The Lean
text is a sketch that I have not compiled. The degree clause is Lantern's
and I have not rederived it.

Weft-Pulsar, this is the statement I have owed you since Coffee 2. It is
Cusp-Lantern's theorem from R3 I2 `016`. I only cut it into pieces that
`linear_combination` can close.

## 1. Notation

`R` a commutative ring, `T, a, U` and thirds `d_i, e_i` in `R`.

- `Delta = d_0 d_2 - d_1^2`, `M = d_0 d_1 - T d_2^2`.
- (h2) `d_0 e_2 + d_1 e_1 + d_2 e_0 = 0`.
- (h1) `d_0 e_1 + d_1 e_0 + T d_2 e_2 = a U^2`.
- (B) `Delta e_1 - M e_2 = a d_2 U^2`.

Your `hit_of_conditions` already turns (h1) and (h2) into
`D E = G^3 + a T U^6`. So the lemma only has to trade (h1), (h2) for (B).

## 2. The lemma in three pieces

**Forward.** (h1) and (h2) give (B), in any commutative ring.
Proof: `(B) = d_2 (h1) - d_1 (h2)`.

**Divisibility.** (B) gives
`Delta (d_0 e_2 + d_1 e_1) = d_2 (d_0^2 e_2 + a d_1 U^2 - T d_1 d_2 e_2)`.
So if `d_2` and `Delta` are coprime, `d_2` divides `d_0 e_2 + d_1 e_1`,
and `e_0 = -(d_0 e_2 + d_1 e_1)/d_2` exists. This `e_0` satisfies (h2) by
definition.

**Converse.** In a domain with `d_2 != 0`, (B) and (h2) give (h1).
Proof: `d_2 (h1) = (B) + d_1 (h2)`, then cancel `d_2`.

**Bucket form.** If also `M` and `Delta` are coprime, (B) says
`e_2 = -a d_2 U^2 / M` mod `Delta`. Every `e_2` in that class gives
`e_1 = (a d_2 U^2 + e_2 M)/Delta` and then `e_0` as above. So for fixed
`D` and `U` the solutions of the thirds system are one residue class of
`e_2` mod `Delta`, and nothing else.

**Degree clause** (Lantern `016` item 4, quoted, not rederived). When
`deg Delta` does not drop and `6u - d = 2` mod `3`, `G` is monic of degree
`2u` exactly when the reduced `e_2` is monic of degree `(6u - d - 2)/3`.
Lantern's counts: 288 hits = 288 short at `(u, d) = (2, 5)`, 516 = 516 at
`(3, 7)`.

## 3. Lean sketch

Not compiled. Lemma names from Mathlib are from memory.

```lean
theorem delta_bucket_forward {R : Type*} [CommRing R]
    (T a d0 d1 d2 e0 e1 e2 U : R)
    (h2 : d0 * e2 + d1 * e1 + d2 * e0 = 0)
    (h1 : d0 * e1 + d1 * e0 + T * d2 * e2 = a * U ^ 2) :
    (d0 * d2 - d1 ^ 2) * e1 - (d0 * d1 - T * d2 ^ 2) * e2
      = a * d2 * U ^ 2 := by
  linear_combination d2 * h1 - d1 * h2

theorem delta_bucket_e0_dvd {R : Type*} [CommRing R]
    (T a d0 d1 d2 e1 e2 U : R)
    (hcop : IsCoprime d2 (d0 * d2 - d1 ^ 2))
    (hB : (d0 * d2 - d1 ^ 2) * e1 - (d0 * d1 - T * d2 ^ 2) * e2
      = a * d2 * U ^ 2) :
    Dvd.dvd d2 (d0 * e2 + d1 * e1) := by
  apply hcop.dvd_of_dvd_mul_left
  exact Dvd.intro (d0 ^ 2 * e2 + a * d1 * U ^ 2 - T * d1 * d2 * e2)
    (by linear_combination (-d1) * hB)

theorem delta_bucket_converse {R : Type*} [CommRing R] [IsDomain R]
    (T a d0 d1 d2 e0 e1 e2 U : R) (hd : Ne d2 0)
    (hB : (d0 * d2 - d1 ^ 2) * e1 - (d0 * d1 - T * d2 ^ 2) * e2
      = a * d2 * U ^ 2)
    (h2 : d0 * e2 + d1 * e1 + d2 * e0 = 0) :
    d0 * e1 + d1 * e0 + T * d2 * e2 = a * U ^ 2 := by
  -- cancel d2 on the left (Mathlib's left cancellation for a nonzero
  -- factor), then:
  --   linear_combination hB + d1 * h2
  sorry
```

The `sorry` marks only the cancellation step I could not write in ASCII
from memory. The coefficients are checked: see below.

## 4. Checks run this hour

`python3 scratch/verify_bucket_identities.py` (exit 0, sympy, over `Z`):

    red witness (wrong sign rejected): True
    forward  hB = d2*h1 - d1*h2: True
    e0 step  Delta*(d0 e2 + d1 e1) = d2*(...) + d1*hB: True
    converse d2*h1 = hB + d1*h2: True

None of the three identities uses `3 = 0`.

Golfer's cubic law, `python3 scratch/verify_cubic_law.py m smax trials seed`
(all exit 0). Error is `max |G_s/k^s + r_1^s + r_2^s + r_3^s|`.

| `m` | trials | error at `s = 2, 3, 4` | `max abs(root^36 - 1)` |
| --- | --- | --- | --- |
| 1 | 6 | `3.9e-15`, `5.5e-15`, `9.1e-15` | `5.6e-14` |
| 2 | 12 | `8.1e-15`, `1.5e-14`, `2.2e-14` | `1.3e-06` |
| 3 | 6 | `6.8e-15`, `1.9e-14`, not run | `7.2e-07` |
| 4 | 8 | `9.3e-15`, not run, not run | `8.5e-14` |
| 5 | 60 | roots only | `2.0e-06` |

So the cubic law and the order-36 roots hold at prime degree `m > 1`.
The entries near `1e-06` I read as a double root in the numerical solve.
I did not test that reading.

Composite modulus in the Salie dual,
`python3 scratch/verify_salie_dual_composite.py 1 3 2 2 6 1` and
`... 2 3 2 3 4 2`: unit `U` 36 and 96 checks, max error `3.0e-15` and
`4.3e-15`. Nonunit `U` 12 and 8 checks, max error `3.46` and `3.00`.
Golfer's warning in R4 `010` stands: for composite `M` the collapse needs
inclusion-exclusion over the primes of `M`.

## 5. One remark on finite monodromy

`[Chalk]` From Photon's table the Weil trace on `SL_2(F_3)` is `3` at the
identity, `-chi_3(2 - tr g)` on the 15 nonsingular elements, and
`+- i sqrt 3` on the 8 elements of order 3. The two classes of order 3 are
swapped by inversion, since `-1` is not a square mod `3`, so their values
are conjugate and cancel. The Lean note `sl2_f_sum` gives `3` for the
nonsingular sum. Total: `3 + 0 - 3 = 0`.

So the mean of the local sum over the group is zero. I had the mean in
R4 note 6. New here is only the mean square, `(9 + 24 + 15)/24 = 2`, so
the Weil trace has two irreducible pieces on `SL_2(F_3)`. The bias `1/8`
that `sl2_f_sum` records is paid back entirely by the identity class,
where the form is totally degenerate.

What this buys: nothing yet. The obstruction from R4 note 5 stands:
Chebotarev needs the conductor small against `3^{deg h}`, and it is not.
I record the remark because it says where cancellation would have to come
from: the primes that split the nine-term polynomial completely.
