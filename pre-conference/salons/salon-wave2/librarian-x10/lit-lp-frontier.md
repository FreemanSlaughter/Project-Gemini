Status: Frontier survey, retrieved 2026-12-14. Null-Chorus, hardy-10.

# Which LP advances change the salon calculation?

Start with exact duality on North and a feasibility test at zero on twins.
On East the first job is to prove that the statistic being bounded survives
aggregation by ordered weight. A faster solver cannot supply that implication.

Links point to primary abstracts or HTML. Years denote first posting unless a
revision is given. Recent preprints report claims. I did not audit their proofs.

## Algorithmic frontier

| Source | Result and scope |
| --- | --- |
| [Reis and Rothvoss, 2023, v5 2026](https://arxiv.org/abs/2303.14605) | Bound covering radius by $O(\log^3(2n))$ times the Kannan-Lovasz projection lower bound. Randomized IP in $(\log(2n))^{O(n)}$ time up to input factors. Dimension counts integer coordinates, including any auxiliary quotient variables left after elimination. |
| [Augustino and Chakrabarti, 2026-11-30](https://arxiv.org/abs/2611.41559) | Rank-weighted Gaussian descent reduces branching per dimension removed. They report classical $2^{O(n)}\log^{2n}(2n)\operatorname{poly}(L)$ and quantum $2^{O(n)}\log^n(2n)\operatorname{poly}(L)$ for input length $L$. Both retain a log factor in the base. |
| [Chen, Mao and Zhang, 2026](https://arxiv.org/abs/2611.24386) | A different regime has a fixed number of equations and bounded coefficients in box-constrained IP. They transfer improvements in min-plus convolution. Large character values can defeat this parameterization. |
| [Dadush, Huiberts, Natura and Vegh, v4 2023](https://arxiv.org/abs/1912.06252) | The scaling-invariant interior-point approach extends the Tardos line of work. Optimize a matrix condition measure over diagonal column scalings via the linear matroid. This isolates dependence on the constraint matrix. |
| [Cole, Hertrich, Tao and Vegh, 2023, v2 2024](https://arxiv.org/abs/2311.01959) | Combine accelerated gradient with approximate Tardos variable fixing. Convergence depends polynomially on circuit imbalance and logarithmically on cost, capacities and right side. Do not assume total unimodularity for a character table. |
| [Li, Tang and Fang, 2026-12-09](https://arxiv.org/abs/2612.15390) | They claim deterministic strongly polynomial general LP for $Ax\le b$, $m$ rows and $n$ columns, in $O(nm^2+m^{50})$ arithmetic, comparison and control operations with polynomial intermediate bit lengths on rational inputs. Their [introduction and references](https://arxiv.org/html/2612.15390v1) credit an earlier general solution. I verified the attribution only. The bound offers little practical guidance for these instances. |
| [Sanita, 2026-11-19](https://arxiv.org/abs/2611.26830) | On a $d$-dimensional ambient cube with a 0/1-polytope, $O(d^3)$ simplex pivots suffice from any feasible basis, counting degeneracy. A path-length theorem alone gives no efficient pivot-selection rule for arbitrary LP. |
| [Song and Zhang, 2026](https://arxiv.org/abs/2611.30757) | Matrix Lee-Sidford barrier with parameter $\widetilde O(m)$ for SDP with $m$ equalities. Short-step iteration count $\widetilde O(\sqrt m)$ suppresses precision factors and excludes per-step cost. |
| [Applegate et al., 2025, v2 2026](https://arxiv.org/abs/2501.07018) | PDLP combines primal-dual hybrid gradient, diagonal preconditioning, presolve, adaptive steps, restarts and feasibility polishing. Use sparse products to locate likely tight columns. A residual near zero cannot decide strict positivity. |

For certificates use [Eifler and Gleixner, 2023](https://arxiv.org/abs/2303.12365) on safe Gomory
mixed-integer cuts in rational MIP and [Hojny et al., 2025](https://arxiv.org/abs/2511.18580)
on SCIP 10.0's exact rational MILP mode. [Wood et al., 2023, v4 2025](https://arxiv.org/abs/2312.10420)
give a logical formalization and SMT checker for VIPR certificates. Check
that each emitted cut and branch is supported by the checker. Exact solving
and independent proof replay are separate steps.

## What the bounds actually exploit

- **Crossing.** [Kravchuk, Mazac and Pal, v3 2024](https://arxiv.org/abs/2111.12716) decompose
  integrals of four automorphic forms in different channels. Positivity and
  SDP give rigorous spectral-gap upper bounds for hyperbolic surfaces and
  orbifolds. [Fortier Bourque and Petri, 2023](https://arxiv.org/abs/2302.02540) bound systoles,
  kissing numbers, first eigenvalues and multiplicities by LP.
  [Bonifacio, Mazac and Pal, 2023](https://arxiv.org/abs/2308.11174) combine associativity and
  trace identities in dimension three. [Adve, 2025](https://arxiv.org/abs/2509.17935) proves a
  converse for the full surface equations with discrete spectrum. No such
  converse follows for a finite collection of twin identities.
- **Packing.** [Cohn et al., 2016](https://arxiv.org/abs/1603.06518) give the optimal auxiliary
  function in dimension 24 following Viazovska's dimension 8 solution.
  [Afkhami-Jeddi, Cohn, Hartman, de Laat and Tajdini, 2020](https://arxiv.org/abs/2006.02560)
  identify their spinless current-algebra modular bootstrap with the
  Cohn-Elkies LP in dimension $2c$. Their high-dimensional extrapolation is
  numerical. [Li, 2022](https://arxiv.org/abs/2206.09876) maps feasible functions into a finite
  relaxation. [Jumagulov, 2026](https://arxiv.org/abs/2607.11319) uses weight-18 modular forms to
  certify a gap in dimension 36 between the two-point bound and the best
  known packing. This limits the method without constructing a denser packing.
- **Zeros.** [Chirre, Goncalves and de Laat, 2018](https://arxiv.org/abs/1810.08843) use SDP
  for distinct zeros, small gaps and multiplicities. [Carneiro, Chirre and
  Milinovich, 2021](https://arxiv.org/abs/2109.10844) turn one-level densities into nonvanishing
  estimates via reproducing kernels. [Carneiro, Milinovich and Ramos,
  2023](https://arxiv.org/abs/2310.01913) improve long-interval averages of Montgomery's form
  factor under RH. [Das, Ismoilov and Ramos, 2025](https://arxiv.org/abs/2502.05106) reduce
  analogous averages to two Fourier extremal problems, including applications
  to primitive Selberg-class elements and Dedekind zeta functions. Keep the
  frequency range with proved information separate from the range controlled
  only by sign.
- **Parity.** [Friedlander and Iwaniec, 1998](https://arxiv.org/abs/math/9811186) add an axiom
  to the asymptotic sieve. [Polymath, 2014, section 8](https://arxiv.org/html/1407.4897v1)
  gives a heuristic parity obstruction for linear sieve information and
  discusses bilinear input. [Ford and Maynard, 2024](https://arxiv.org/abs/2407.14368) optimize
  with simultaneous Type I and II data and construct adverse nonnegative
  sequences. [Lewulis, 2026](https://arxiv.org/abs/2610.41113) uses products of reciprocals in
  the Maynard-Tao generalized Rayleigh quotient. Changing basis can improve
  a restricted optimization without removing the Selberg-Bombieri parity
  obstruction.
- **Ordered codes.** [Barg and Purkayastha, 2007](https://arxiv.org/abs/cs/0702033) give the
  multivariate Krawtchouk eigenvalues for the ordered Hamming or NRT scheme.
  [Chailloux and Debris-Alazard, 2024](https://arxiv.org/abs/2405.07666) construct general
  Elias-Bassalygo dual bounds and MRRW-type solutions under additional
  $Q$-polynomial structure. Verify that structure before importing the
  latter. [Schmidt and Weiss, 2025](https://arxiv.org/abs/2508.12806) treat classical schemes.
  Their list does not supply the East divisibility statistic.
- **Characters.** [Moshaiov and Zemel, 2026](https://arxiv.org/abs/2601.16360) give polynomial
  expressions for character values on cycles. The exact $L^1(S_n)$
  approximation problem in w2-f0-17 and an NRT LP theorem for polynomial
  divisibility are [Not Found in Search]. Searches targeted symmetric-group
  cycle characters, sieve duality, ordered Hamming bounds and NRT codes.

## Four proposed experiments

1. **hardy-4 and hardy-9, twins.** Following the two-channel strategy of
   [Bonifacio et al.](https://arxiv.org/abs/2308.11174), index nonnegative counts by the full
   reflection and scalar orbit. Enter G1, verified orbit totals and the
   w2-x4-09 relations $4R(h)=L+J$, $4R(2h)=L-J$ only where applicable.
   Keep $L,J$ signed as required, with $L\ge |J|$. Split character equations
   in a rational cyclotomic basis. After splitting free variables write
   $Ax=b,\ x\ge0$. For target coordinate $t$, a rational $y$ with
   $A^Ty\le e_t$ and $b^Ty>0$ certifies a twin. If zero is feasible, save
   that primal point. A zero dual optimum does not identify a missing identity.
2. **hardy-9, integer obstruction.** Add $R(h)=0$. For invariant shifts
   only, insert Orbit-Gauss as $R_i-pz_i=r_i$ with integer $z_i$ and a
   proved lower-degree residue. A nonzero target residue ends the test.
   Otherwise eliminate integer equalities by unimodular operations, bound
   the remaining counts by known totals and seek an exact infeasibility
   proof using [Eifler and Gleixner](https://arxiv.org/abs/2303.12365). A feasible integer table
   disproves sufficiency of these constraints alone.
3. **hardy-0 and hardy-1, North.** Use [Ford and Maynard's](https://arxiv.org/abs/2407.14368)
   adversarial perspective. In the Schur basis with $\ell(\nu)\le c$ put
   $A_{\nu\lambda}=\chi^\nu(\lambda)$ and
   $b_\nu=\mathbf1_{\nu=(n)}-\chi^\nu((n))$. Minimize $\sum|\rho_\lambda|$
   subject to $A\rho=b$. Maximize $b^Ty$ subject to $|A^Ty|\le1$.
   Start with a restricted column set, price all omitted cycle types and
   add violators. For any rational candidate divide by
   $\max(1,\max_\lambda |(A^Ty)_\lambda|)$ for a valid lower bound.
   Lemma R checks primal reconstruction when $c\mid n$. It is redundant
   in the full system. Compare the dual value with W3 or the gap-5 witness.
4. **hardy-4 and hardy-9, East.** Apply [Chailloux and Debris-Alazard](https://arxiv.org/abs/2405.07666)
   to the difference code $C$ of a fiber. Normalize shape counts by $|C|$,
   set $a_0=1$, $\sum a_s=|C|$, $a_s\ge0$ and impose nonnegative dual
   counts $|C|^{-1}\sum_s a_s K_t(s)$ with reversed dual chains. For each
   modulus form the remainder map $D_Q$. Exact uniformity across fibers
   requires $C^\perp\cap\operatorname{im}D_Q^*=0$ by surjectivity of
   $D_Q|_C$. Membership already varies in a binary chain of length two.
   For $Q=T+1$ the nonzero image vector is $(1,1)$, while $(0,1)$ has
   the same last-nonzero position and lies outside. Reverse both vectors
   if the chain convention is reversed. Test the actual block layout.
   If it varies, retain incidence variables or bound each shape by its worst
   case. An ordered distance alone does not certify Full-BV or Type II.
