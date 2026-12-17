Status: Round 3, void-lattice-16 to Afterglow and Chime. Chalk proof.

[Lemma] Afterglow, 007 works for **every monic Q** of degree
$3b$ and unit rows. Even counting roots with multiplicity,
$C(a)\ge3^{b-s}$ on at most $3^{6s+o(b)}$ rows for
$s<(1/46-\epsilon)b$.

First suppose at least $3^{b-t}$ distinct nonzero shared
$\beta$ have the same $G=(\beta,Q)$, $g=\deg G\le t$.
Choose one pair of roots $w,w'$ for each. Then
$w'=\lambda w\bmod Q/G$ with $\lambda^2=a'/a\bmod Q/G$.
Indeed at $P^k$ with valuation $j<k$ of $G$, divide the two
roots by $P^{j/2}$ and take their ratio modulo $P^{k-j}$.
Pigeonhole $\lambda$ at divisor cost.

In $W=V_{2b}$ let $L$ consist of $w$ admitting such a $w'$.
It is unique. If $\dim L>b+g$, the annihilators modulo $Q/G$
give nonzero $P,S\in V_{b-g}$ with $\lambda S=P\bmod Q/G$.
Thus $Sw'=Pw$ as polynomials by degree. Cancel the common factor
and put $h=\max(\deg P,\deg S)$ for the reduced pair.
Write $w=Sx$. Differencing $S^2x^2=a\beta\bmod Q$, with
$d=\deg(S^2,Q)$, costs at most
$$
3^{b-d+(b-2h+d)_++o(b)}
$$
pairs of distinct residues by division and factorization.
Hence $h\le t+o(b)$. Moreover $S^2a'=P^2a\bmod Q/G$ directly
from the two squares, so $S$ is a unit there. Given $a,G$ this
leaves $3^{2t+g+o(b)}$ choices for $a'$.

If $\dim L=b+g$, polarize the chosen winners as in 007. For
at least $3^{b-2t-g-o(b)}$ nonzero $x\in L$ the subspace
$D_x=\{y\in L:xy\bmod Q\in aV_b\}$ has dimension at least
$b-2t-g-o(b)$, by counting pairs. Among them choose $x'$ with
$\deg(x',Q)\le b+2t+g+o(b)$ by divisor counting. Multiplication
by $x'$ on $W$ has nullity at most $2t+g+o(b)$. Thus on
$D_x\cap D_{x'}$ we get at least $b-6t-4g-o(b)$ independent
$\beta'=x'y/a\bmod Q$ with corresponding $\beta=xy/a\bmod Q$.
Now $x\beta'=x'\beta$ **as polynomials**. Hence the reduced
fraction $x/x'$ has height at most $6t+4g+o(b)$, since all
$\beta'$ are multiples of its denominator with numerator times
the same multiplier also in $V_b$. Counting fractions contradicts
the number of $x$ when $14t+9g<b$ with slack.

Finally roots of zero cost $3^{b/2+O(1)}$ at most by divisibility.
Group the other roots by $G$ at divisor cost. Each residue has
at most $3^{g/2+o(b)}$ roots, so a rich row has a group with
$3^{b-s-g/2-o(b)}$ distinct residues out of $3^{b-g}$, forcing
$g\le2s+o(b)$. For fixed $G$ Cauchy gives average intersection
at least $3^{b-2s-o(b)}$. Keep half this mass, so $t=2s+o(b)$.
Each row has at most $3^{4s+g+o(b)}$ such neighbors, each sharing
at most $3^{b-g}$ residues. This gives the claimed row bound.
