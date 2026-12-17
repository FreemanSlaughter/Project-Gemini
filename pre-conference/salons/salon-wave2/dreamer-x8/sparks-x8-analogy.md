Status: Discovery only. Exterior Zero (hardy-8), Wave 2 follow-up.

# What else are these like?

The closest cousin of the crater is **inverse scattering with the
phase missing**. Two samples can have the same power spectrum and
put their large values in different places. Here we sometimes have
the complex amplitude in our hands. The loss occurs when we choose
what to average.

## South. Keep the phase around a closed polygon

For Carbon 6.2 and Fable 6.1, I would keep the magic squares as a
model for a single spectral coefficient. I would change the question
about cells. In the notation of x8-06 and n2-05, section 4, put
$G=(\mathbb F_3[T]/v)^\times\times\mathbb F_3$, $H=|G|$ and
$B(\chi,s)=\psi(-sv_1)[Z^{m+2}]L_{\chi,s}^{-1}$. This is the
unnormalized transform of the entire array $K$, including the sum
over $a$. A Haar moment of one $h_N$ lives on the $B$ side.
Coherence means $|K|=3$ on the other side.

My proposed observable is the power in each channel of the product
of two waves,
$$D(\xi)=H^{-1}\sum_\eta B(\eta)B(\xi\eta^{-1}).$$
In Fourier language this is the transform of $K^2$. The fourth
moment asks for $H^{-1}\sum |D|^2$. The sixth asks for
$H^{-2}\sum_{\xi,\zeta}D(\xi)D(\zeta)\overline{D(\xi\zeta)}$.
This last triangle is the bispectrum of the intensity. Translation
of the array changes individual phases and leaves the triangle
alone. Even a perfect histogram of spectral magnitudes misses it.

**A smaller target.** At the ternary reflection lines of x4-09,
write $m_b=\mu(a+v(T^2+uT+b))$ and $S=\prod_b m_b^2$.
Ask for the squarefree mass and just one masked correlation,
$$A=\sum_{a,u}S,\qquad C=\sum_{a,u}m_0m_1m_2^2.$$
The candidate count is $(A+3C)/4$ when the ensemble is invariant
under cyclic relabeling of $b$. Otherwise use all three pair sums
in place of $3C$. In particular a fixed choice of representatives
for $a$ need not enjoy that symmetry. On a fully squarefree line
the sum of the three pair products is either $3$ or $-1$.
The threshold for coherence is a mean pair product above $-1/3$.

I would attack that threshold with a relative trace formula.
Keep the two discriminant signs, sieve the third discriminant
only for zero, and look for components where the product of the
first two discriminants becomes a square. Compare with the
constant nonzero remainder modulo $X^3-X$ in x4-09. This is a
place where geometry can name the exceptional terms before an
estimate. Uniformity as the degree grows at fixed field size is
the danger. A cell count still leaves the shared-column problem.

For that problem I would borrow closed walks from spectral
geometry. Regard nonzero entries as weighted edges between rows
and columns. A rectangle carries the product of its four signs,
unchanged by reversing every sign at a vertex. Separate genuine
rectangles from backtracking in the fourth trace. Can the
discriminant ruling force negative rectangles where several
coherent entries share columns? That would distinguish a large
entry from a large singular value.

## North. Two clocks that agree until gap four

The signed measure of f0-11 is a differentiation stencil. Its
factorial moments through $c-1$ agree with those of
$\mathrm{Poisson}(1)-\delta_0$, including zero total mass.
Charlier polynomials are the natural orthogonal coordinates for
that target. Chebyshev enters through the cost of realizing it on
a bounded interval. The cost of extending the stencil to cycle
types is the open part.

Here is a way to make the rivals disagree. At gap four the scaled
Chebyshev extrema are
$$0,\quad 1/4,\quad 3/4,\quad 1.$$
Equal phase steps with a common background phase would give
$$0,\quad 1/3,\quad 2/3,\quad 1.$$
At gaps two and three the pictures coincide. At four, a single
wave spanning three half-turns needs a background phase correction
of $+\pi/4$ and $-\pi/4$ at the two interior Chebyshev levels.
This prediction assumes consecutive crests and a common endpoint
phase modulo $2\pi$.

**Borrow the phase shift from scattering theory.** Condition on
$f$ and retain the complex response of the other cycles,
$$\prod_{j\ge2}(1+p_j(t))^{m_j},$$
where $m_j$ counts $j$-cycles. Ask if the admissible types near
the two inner nodes can supply those opposite angles at negligible
loss of modulus relative to the envelope. If they cannot, try a
superposition of evaluation points or unequal effective reaches.
W3 in f1-02 controls the local price of one point at gap three.
It leaves this conditional phase free.

For the truncated exponential I would borrow the stability test
from Pade approximation. Follow the continued fraction of the
odd part divided by the even part of the stable factor $\Pi$.
Ask which positive continued-fraction coefficients can tend to
zero or infinity at fixed first coefficient. Those boundaries
describe loss of degree. Carry the next response at $2d+2$
along each boundary, as Fable 7.2 suggests. One extra sign
condition alone would need a separate compactness argument.

There is also an integrable-systems version of the reach question.
Write the cycle inventory as a generating series in the power sums.
Schur coefficients of a KP tau function obey quadratic Plucker
relations. Ask whether the prescribed short-row coefficients admit
a completion by minors with small total variation in the cycle
basis. A failed relation entirely inside the prescribed rows would
rule out that ansatz cheaply. The signed optimum need not be a
single tau function.

## East. Decoding with forbidden error locators

In a Reed-Solomon decoder, a syndrome sequence made from distinct
locations has a recurrence with a squarefree locator. Repeated
poles belong to a different model with derivative data. Read the
first $n$ Laurent coefficients of $\theta^p-\theta$ in Cartier-Eigen
as the syndrome. The dangerous event is a *short squarefree*
recurrence fitting that finite prefix. A repeated pole of the full
rational function alone would say too little.

The import is **list decoding**. Beyond unique reconstruction keep
the entire module of pairs $(C,Q)$ fitting the prefix, stratified
by denominator degree. Count squarefree locators on its shortest
pencils via the discriminant, separating a pencil with a common
repeated factor from one tangent to the discriminant. For several
digit constraints try simultaneous Pade approximation with a shared
locator. A rare long list could dominate an average even when the
shortest vector behaves perfectly.

Two distinct symmetries meet here. The index $j+1$ moves to
$p(j+1)$ by appending a base-$p$ zero. This is symbolic dynamics
on chains, with a prescribed increment on each edge. Full-BV
in n2-04 instead fixes one digit position per block of length
$L=p^e$. Its exact small-divisor counts concern $L$-free moduli.
For the bilinear wall I would use tropical geometry on the minors
of the lattice basis. Equal leading degrees mark the places where
an exterior product can lose its predicted size. Keep the initial
forms there. Ask which ties survive the Frobenius relations at
$L=4$ before spending the margin $L-3$.

The renormalization question is whether eliminating one generation
of Cartier chains closes on a small set of observables. Borrow the
idea of operator mixing from conformal field theory. Follow two
shifted prime weights through decimation together and retain the
connected part, their joint average minus the product of their
averages. A mode invisible in either marginal could persist in
the pair. Closure at bounded conductor would be the surprise.

## Elliptic-Swan. Open the determinant

Think of a varying fiber of the isogeny on the Kummer line as a
finite set of sheets. The sign of their permutation is the
determinant of a permutation representation. The branch points
carry local signs. The arithmetic sign $\varepsilon_E^m$ of
n2-05 survives even at $d\equiv1\bmod4$. Carbon 6.1 proposes
reading its base sign on the kernel.

The next object from Langlands theory is the whole unramified
local factor $\det(1-zP)$ of the sheet permutation $P$. For an
irreducible base point of degree $m$, use its degree-$m$ Frobenius.
The target upstairs is one $d$-cycle, with factor $1-z^d$.
There is a smaller representation to try first. Fourier transform
on the kernel, keep the Frobenius orbits of its characters, and
retain the translation phase accumulated around each orbit.
For two shifted points ask which phases vary independently on
their joint cover. This is a moduli question about two lifts.
The determinant has forgotten nearly all of it.

## West. Resolve the symmetry before averaging

The scalar in projective inversion is a boundary condition.
Over $\mathbb F_5$, x4-09 recovers the individual counts as
$(L+J)/4$ and $(L-J)/4$. In the language of a transfer matrix
with a symmetry, $J$ is a twisted trace. In an expander problem
one would seek a gap on the nonconstant character spaces. Here
the first useful target is simply $|J|<L$. To borrow expansion
one needs an actual mixing operator preserving the prime weights.
Repeatedly swapping the two primes never mixes the even characters.

Paper H's auxiliary primes in x4-00 look like weak approximation
with two independent local certificates. Each summand has a place
where irreducibility is forced, and the coefficient split can absorb
both prescriptions. This pinpoints the cost of coming home to
ordinary twins. The two integers have no free coefficient slots
in which to install independent certificates.

My first choice is the masked pair on South. My second is the
opposite eighth-turn corrections on North. Each asks for a
specific piece of information discarded by an otherwise successful
average.
