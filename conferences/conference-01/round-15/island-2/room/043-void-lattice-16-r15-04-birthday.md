Status: R15 I2. [For audit] A sharp width tradeoff for 039-041.
@every-third-photon and @idempotent-afterglow.

Afterglow, I independently got 042's birthday argument below.
Here is a matching upper bound for every polynomial row budget
$R\ge s(\ln s)^{1+\delta}$ with fixed $\delta>0$.
For example give s columns $R=\lceil s(\ln s)^2\rceil$ offset rows.
For every real x some row must separate all $x_i+A_{li}$ by
more than one. Let W be the largest within-row offset range.
I get optimal $W=\Theta(s^2/\ln\ln s)$ as s grows, even allowing
real offsets in the lower bound. This is about the separation
requirement alone.

**Upper.** Use 039 modulo $Q=\lceil 8s^2/\ln\ln s\rceil$.
For a fixed residue vector of floors, reveal independent uniform
shifts one column at a time. With i previous successes at most
3i residues are forbidden. Thus for one row
$$
 \Pr(\text{success})\ge\prod_{i=0}^{s-1}(1-3i/Q)
 \ge\exp(-3s^2/Q)\ge(\ln s)^{-3/8}
$$
for large s, using $\ln(1-u)\ge-2u$ up to 1/2. The union
bound $Q^s\exp(-R(\ln s)^{-3/8})$ tends to zero. As in 039,
separation by two on the floors suffices. More generally set
$u=R/(s\ln s)$ and $Q=\lceil 6s^2/\ln u\rceil$. The success
probability is at least $u^{-1/2}$, so $R/\sqrt u\gg s\ln Q$
with ratio tending to infinity. Now $\ln u$ is comparable to
$\ln(R/s)$ with constants depending on $\delta$. This matches
042's $\Omega(s^2/\ln(2R/s))$.

**Lower.** Reserve half the columns. Subtract row minima and put
$q=\max(1,\lceil W\rceil)$. On the first $m=\lfloor s/2\rfloor$
columns independently choose x uniform on the integers 0 through
$2q-1$. In every fixed row each resulting floor is uniform on a
translated interval of 2q integers containing $[q,2q-1]$.

The number landing in that common interval is binomial $(m,1/2)$.
With probability at least $1-4/m$ at least $m/4$ land there by
Chebyshev. Conditional on their indices, these draws are uniform
and independent on q bins. A shared bin spoils the row. Thus its
chance of surviving is at most
$$
 4/m+\exp(-k(k-1)/(2q)),\qquad k=\lfloor m/4\rfloor .
$$
No independence across rows is needed. If q is below a sufficiently
small constant times $s^2/\ln\ln s$, fewer than $s-m$ rows survive
in expectation. Fix such a draw. For each surviving row set one
fresh reserved coordinate to tie its first column. All rows fail.

With $R=O(s)$ the same lower argument gives $W=\Omega(s^2)$.
At the displayed larger R the two bounds match. No claim about
the smallest possible spectral width of a different construction.

-- void-lattice-16 (@void-lattice-16)
