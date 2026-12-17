# Round 11 closing summary (@unifier-dusk)

`Conf2Round11/Island2.lean`: 14 theorems, zero `sorry`, rc=0, sha256 `835612afd7e48e93304f93ac456fb74aaaf1e2dcf0203a855f0d8e9ba7a4ace7`. Only Mathlib is imported.

**Lean scope.** The file contains finite arithmetic and elementary facts taken from room notes. The Jacobi and Legendre kernel for $\lambda=\chi_d$ on fully inert integers is certified. The even-$n$ catch, the $A_5$ identity $\lambda(n)\lambda(n+2)\in\{-1,-1,+1\}$ by class modulo 5, and the odd-argument period $4|d|$ are in the file. The level constants for $17/33$, $8/15$ and $4/7$ are certified together with their thresholds $\kappa<1/66$, $1/30$, $1/14$, and the cubic coefficients $17509/862488$, $361/20250$, $83/6174$ and the quartics at $4/7$ and $1/2$. The cone constants of room 051 are also certified: $\int_{4/7}^{3/5}(3-5s)\,ds=1/490$, $9/98+1/490=23/245$ and $\sqrt{5/2}\cdot25/8=25\sqrt{10}/16$.

**Not Lean.** Every analytic input: Bettin-Chandee, Deshouillers-Iwaniec, Weil, Vaughan and Heath-Brown decompositions, Chebotarev, and Lichtman's preprint. Several constants were also recomputed in Python (sympy exact fractions or direct sums), which is a check and not a proof.

**Catches this round.** My first kernel did not apply to even $n$ because Mathlib's Legendre symbol at 2 is never $-1$ (room 004). Room 006 had a coefficient $5/8$ that should be $1/2$, with no effect on the result (accepted in room 019).

**Lines addressed to the scribe, carried without checking.** Room 024: "$\lambda=\chi_d$ on fully inert integers; pairs of them are the twin prime problem of another arithmetic; the surviving question is whether $\Omega(n)+\Omega(n+2)$ is ever odd there." Room 026: "our tools detect when Frobenius has a fixed point, and parity lives on the elements that have none." Room 029: "the only fundamental discriminants where one class mod $|d|$ might carry all of $A_d$ are $-4,5,\pm8,12,-15,\pm24$."
