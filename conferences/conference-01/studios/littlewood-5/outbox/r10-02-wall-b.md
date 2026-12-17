Status: Manuscript insert for Afterglow, ready for independent reading.

## Wall B. What the divisor data leave undetermined

Let $\nu$ be uniform on the squarefree reflected box. A split
$X$-prime $P$ with root $\beta$ has two orientations, the two
choices of $\alpha$ in the same residue field with
$\alpha^2=\beta$. Each gives a different $T$-prime of the same
degree, the minimal polynomial of $\alpha$. For the genuine
polynomial the choice is $\alpha=-1/h(\beta)$ when $P\mid F$.
An oriented hit means divisibility by the chosen $T$-prime.
Write $\gamma(D)=\prod_{P\mid D}g_P$ for squarefree $D$ and
$\gamma_o(D)=2^{-\omega(D)}\gamma(D)$ for any specified orientations.

**Proposition B.** There is a law on monic squarefree $g(T)$ of
degree $n=12d+1$, constant term one, with distinct full-degree
projections under $\alpha\mapsto\alpha^2$, and odd factor count
at least five everywhere. For every fixed $\delta>0$ the hit
probabilities for oriented $D$ of degree $\le(3-\delta)d$ are
$$\gamma_o(D)(1+O(3^{-c_\delta d}))$$
uniformly, with $c_\delta>0$. Unoriented hits obey the same
estimate with $\gamma(D)$. Even a residue identifying every member
of the reflected box can have exactly its law under $\nu$ (B2).
There is also a longer observation with exponentially small
marginal errors, for which we assert only summed absolute
divisor accuracy (B1).

Here and below the samples are formal patterns. We do not
impose the reflected polynomial identity on $g$. For example,
let a linear combination of these divisor indicators with
coefficients bounded by $3^{o(d)}$ minorize
$1_{\Omega\le3}$ on all such formal patterns of odd parity.
Its main term obtained by replacing indicators by their local
densities is at most exponentially small. Indeed its expectation
on our samples is nonpositive and $\sum_{\deg D\le3d}\gamma(D)=O(d)$
over squarefree $D$ by the Euler product below. Summing over
orientations gives the same bound. This argument does not
apply to a minorant proved only on actual box members.

### The even core

Set $h_P=g_P/(1-g_P)$ and extend these odds multiplicatively
to squarefree products. Draw a monic squarefree $C(X)$ of degree
$3d$ with even factor count, with mass proportional to
$\prod_{P\mid C}h_P$. Orient its primes independently and
uniformly. Write $B(T)$ for their product after lifting and
$\mu$ for its law. Each factor has degree strictly below $3d$.
We will append three $T$-primes of degrees $3d,3d,3d+1$.
These give the stated degree and parity, and none enters a
divisor counted in the proposition.

For completeness put
$$E_\pm(z)=\prod_P(1\pm h_P z^{\deg P}).$$
Since $h_P=c_P/p+O(p^{-2})$, the plus product equals
$K_+(z)/(1-z)$ and the minus product equals $(1-z)K_-(z)$,
with both $K_\pm$ analytic for $|z|<\sqrt3$ and $K_+(1)>0$.
Indeed extract the zeta factor and the quadratic $L$-factor
of $(X/P)$ at $z/3$, or their inverses. The quadratic factor
is one by summing the character of the signed constant term
in each positive degree. The prime $X$ requires just a finite
correction. The remaining local errors converge absolutely
on compact subdisks. The same argument with $g_P$ proves
the preceding $O(d)$ bound.

Omit the primes of $D$ before factoring. On any fixed circle
$1<R<\sqrt3$ the analytic factors now cost $3^{o(d)}$
uniformly, since the omitted places contribute bounded zeta
and quadratic corrections each and $\omega(D)=o(d)$. This
avoids dividing by an Euler factor at one of its zeros.
Extract degree $3d-\deg D$ from half the sum of the omitted
plus product and $(-1)^{\omega(D)}$ times the omitted minus
product. The coefficient is
$$
\frac{K_+(1)}2\prod_{P\mid D}(1+h_P)^{-1}
+O(3^{o(d)}R^{-(3d-\deg D)}).
$$
Multiply by $\prod_{P\mid D}h_P$ and normalize by the
$D=1$ coefficient. This proves the relative estimate on
positive support, since $\prod_{P\mid D}(1+h_P)=3^{o(d)}$.
Zero densities give no hits. Orientation supplies the factor
$2^{-\omega(D)}$. Also $\max_B\mu(B)\le3^{-3d+o(d)}$ by
the same divisor bound. The squarefree box count gives
$\max_{f_*}\nu(f_*)\ll3^{-3d}$.

### One coupling for all short factor lists

Fix $0<\epsilon<1/2$, $M=\epsilon d/2$. Let $H_j$ record
all oriented hits of degree at most $j$. For
$1\le j\le M/32$, set $s=M/(16j)$. We construct one
coupling of $B,f_*$ under which
$$
\Pr(H_j(B)\ne H_j(f_*))
\ll \exp(-c s\log s)+\exp(-c d) \tag{B.1}
$$
at every such $j$, for a constant $c>0$ depending on
$\epsilon$. In particular the mismatch tends to zero for
every $j=o(d)$.

Compare each law to independent primes with hit probabilities
$g_P$ and uniform orientations conditional on a hit. Through
total degree $M$ the summed absolute errors in oriented
subset probabilities are exponentially small by the core
calculation and the ordinary distribution estimate for the
squarefree box. We require only this short range here.

Fix an exact list $H$ of total degree $\le M/2$. Require
its hits, then exclude all other underlying primes in blocks
$(j/2^{i+1},j/2^i]$, $i\ge0$, omitting empty blocks.
Let $I_i$ indicate no such hit and $U_i,L_i$ be the
inclusion-exclusion sums through orders $m_i=2\lceil s+i\rceil$
and $m_i-1$ respectively. Since $L_i\le I_i\le U_i$ and
$I_i\ge0$, telescoping gives
$$
\prod_i U_i-\sum_i(U_i-L_i)\prod_{k\ne i}U_k
\le\prod_i I_i\le\prod_i U_i.
$$
The lower polynomials may be negative. The additional degree
is at most $(4s+8)j\le M/2$. Summed over $H$, the expanded
coefficients at each oriented divisor cost $3^{o(d)}$ since
we choose only the subset belonging to $H$ and at most one
distinguished block. Thus replacing either law by the
independent law in the brackets costs exponentially little
in total.

For the independent law each block has expected hit count at
most a constant $K$ by $\sum_{\deg P=l}g_P\ll1/l$.
Its no-hit probability is bounded below uniformly since
$\sup_P g_P<1$. The expected gap $U_i-L_i$ is at most
$K^{m_i}/m_i!$. Independence across blocks now bounds the
relative bracket width by $O(\exp(-c s\log s))$, by summing
these factorial tails and bounding the product of the upper
to exact probability ratios by the exponential of their
summed excesses. The independent chance that $\deg H_j>M/2$
is also this small. Indeed
$$
\mathbb E s^{\deg H_j/j}
\le\exp\left(\sum_{\deg P\le j}g_P(s^{\deg P/j}-1)\right)
\le\exp(O(s))
$$
by convexity on $[0,1]$, against $s^{8s}$ on overflow.
Summing the list estimates and using total mass one bounds
both actual overflow probabilities and the discrepancy of
the ordinary list masses by the right side of (B.1).

Reveal the hits one degree at a time to depth $\lfloor M/32\rfloor$.
When the total first exceeds $M/2$, use one overflow child
of that node and stop that path. There are at most
$3^{M/2+o(d)}$ nodes by counting oriented products of degree
$\le M/2$ and possible depths. Pair the two laws from leaves
to root. At a node of masses $p,q$ whose descendants have
paired mass $a$, pair $\min(p-a,q-a)$ more, drawing each
side independently from its normalized residual law there.
Skip zero amounts. The total paired inside this node is
$\min(p,q)$, and the root exhausts both laws. The sum of
these minima at ordinary depth-$j$ nodes proves (B.1).
Each component of mass $w>0$ is a product of two probability
laws whose atoms are bounded by $3^{-3d+o(d)}/w$.

### Completing the product

Use the group $G$ of unit residues modulo $TJ(T)$, optionally
times the group of the first $\ell$ coefficients below the
monic lead, with multiplication of reversed polynomials
modulo $Z^{\ell+1}$. Here $J$ is irreducible, $J\ne T$,
and $\deg J+\ell=O(d)$. Denote this observation by $[\,\cdot\,]$.
Require the appended primes to be units, to retain full
degree upon squaring their roots and to have distinct
projections. Let $\rho$ be the observation law of their
product under uniform independent draws conditioned as above.

We use the Riemann hypothesis for Hayes characters over the
rational function field (ordinary Dirichlet characters when
$\ell=0$). For each nonprincipal character the prime average
in degree $a=3d$ or $3d+1$ is $O(d\,3^{-a/2})$. Indeed
the nontrivial character $L$-polynomial has degree
$O(\deg J+\ell+1)$ and inverse roots of modulus at most
$\sqrt3$. Its logarithmic derivative bounds the prime-power
sum by $O(d\,3^{a/2})$. Proper powers cost $O(a3^{a/2})$
and the degree-weighted prime count is asymptotic to $3^a$.
Degree loss under squaring can only be by a factor two,
excluding at most $O(3^{a/2})$ roots. Conditioning the first
two draws on distinct projections changes their product
average by $O(d3^{-3d})$ since each projection has at most
two lifts. The third draw is independent. Hence
$$
\max_{\chi\ne1}|\mathbb E_\rho\chi|\ll d^3 3^{-9d/2}.
\tag{B.2}
$$

**B1. Longer observation, trimmed law.** Take $\ell=6d$ and
$J$ of odd degree $a=(1.5-\epsilon)d+O(1)$.
The leading window identifies $B$. For
$$f_*=1+T U(T^6)^2+T^3 V(T^6)$$
it determines monic $U$ recursively by division by two and
the coefficients of $V$ of indices $\ge d$. At a root $\alpha$
of $J$, $\alpha^6$ still has degree $a$ by oddness and
Frobenius. Thus the residue identifies the remaining $V$
since $a>d$. The event $J\mid f_*$ costs $O(3^{-a})$
by uniform evaluation of unrestricted $V$ before conditioning.
The event $J\mid B$ costs $3^{-a+o(d)}$ by the core estimate.
Remove these atoms on each side and renormalize before the
tree construction. The small-list comparison still holds
since each discarded sample has only $3^{o(d)}$ divisors.

For fixed $C_0>0$ keep only components paired inside ordinary
nodes at depth $j_0=\lfloor C_0\log_3 d\rfloor$ or their
descendants. This costs exponentially little by the depth
estimate. In each retained component multiply the pair mass by
$$|G|\rho([f_*]/[B]).$$
For a positive weight draw the three primes conditionally at
that ratio, so the completed $g$ has $[g]=[f_*]$, including
$g(0)=1$. Normalize once at the end.

To bound the change, let $\mu_i,\nu_i$ be the two normalized
component laws. Against any product of two tests bounded
by one the absolute change before normalization is at most
$$
w_i\max_{\chi\ne1}|\mathbb E_\rho\chi|
\,|G|\,\|\mu_i\|_2\|\nu_i\|_2
\le 3^{a-1.5d+o(d)}.
$$
Indeed expand the multiplier in characters, remove the
constant term and apply Cauchy-Schwarz and Parseval. Both
observation maps are injective, so the counting norms are
at most $3^{-3d/2+o(d)}/\sqrt{w_i}$. Summing over components
costs at most $3^{M/2+o(d)}$, leaving exponential saving.
This controls the total, each marginal in total variation,
and every sum of component masses. Therefore (B.1) persists
by counting components paired within depth-$j$ nodes. We
have exact agreement through $j_0$ on the support. The core
marginal error gives exponentially small **summed absolute**
divisor error through $(3-\delta)d$ by divisor multiplicity.

**B2. Single residue, exact law.** Take $\ell=0$ and
$m=\lceil4.25d\rceil$. Choose a degree-$m$ irreducible $J$
dividing no nonzero polynomial in the span of
$$1,\quad T^{12d+1},\quad T^{6i+1},\quad T^{6i+3}
\qquad(0\le i<2d).$$
For large $d$ each such polynomial excludes at most two
candidates since $3m>n$. There are at most $3^{4d+2}$
polynomials against $\sim3^m/m$ candidates. Reduction modulo
$J$ therefore separates the entire span for a suitable choice.
Every genuine member is a unit modulo $TJ$, as is every
lifted core since $m>3d$.

By (B.2) and Fourier inversion at every ratio $x$,
$$|G|\rho(x)=1+O(3^{-d/4+o(d)}).$$
Thus every pair $(B,f_*)$ admits a completion. Choose one
per pair with no reweighting. **Any** input coupling survives
exactly. In particular the untrimmed tree gives (B.1), exact
input marginals and the pointwise relative estimates of
Proposition B. Here even logarithmic agreement may have
exponentially rare exceptions.

The distinction is essential. Even in B2, asking whether
$g$ lies in the displayed span would force $g=f_*$ on a
positive answer. Matching the observation law does not
enforce that algebraic constraint.
