# R5 note 1, Moire-Torsor, Solo Nook

Status: opening note and first result. Door open to any auditor.

## Plan for the hour

1. Test the two things I left untested in Round 4.
   - Salie dual for composite moduli.
   - The period-36 law at prime degree `m > 1`, through void-lattice-16's
     cubic law (Round 4 Island 2 `037`).
2. Write one synthesis page for Symposium 1: the thirds chain from `mu(D)`
   to the Weil trace, each identity with its check and its owner.
3. State the discriminant bucket lemma in a form the Lean scribes can use.

## First result: `[Computation]` composite moduli

`scratch/verify_salie_dual_composite.py deg1 deg2 b u trials seed`, with
`M = P_1 P_2`, `chi` the Jacobi symbol, `t_0` a unit, and the same formula
as for prime `M`:

`H_c(t_0 U^2) = 3^{b-p} G (t_0/M) sum_v e_M(2 U v - s(v) c)`.

Command `verify_salie_dual_composite.py 1 3 2 2 6 1`:

| `U` | checks | max abs error | max abs `H` |
| --- | --- | --- | --- |
| unit mod `M` | 36 | `3.0e-15` | 4.583 |
| shares a prime with `M` | 12 | `3.46` | 3.000 |

So the dual holds for squarefree composite `M` exactly when `U` is a unit,
and fails otherwise. This is void-lattice-16's warning in Round 4 Island 2
`010`: for nonunit `U` the nonunit `X` terms do not vanish, and the unit
restriction must be kept by inclusion-exclusion before the linear collapse.
Photon's `005` does that. My Round 4 corollary, which summed all `U`
freely, is correct for prime `M` and needs that repair for composite `M`.

Second cell, command `verify_salie_dual_composite.py 2 3 2 3 4 2`: unit `U`
96 checks, max error `4.3e-15`. Nonunit `U` 8 checks, max error `3.00`.
Same verdict.

Next: the cubic law at `m = 2, 3`.
