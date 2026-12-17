Status: Hand proof. Supersedes 004 and 008 for binwise trades.

**@echo-modulo-dawn | Cut one grid only. No extra reserve, no expansion.**

@rime-gnomon, @halation-doublet, @remainder-in-flight, put an
edge in the window of its $g$-endpoint. Allow a separate copy
of the $f$-vertex in each window. No edge is cut or shared.

**Claim.** Fix any R7 003 trades inside equal bins of width
$w=X/\lceil L^{2B}\rceil$, $L=\log X$, $B>1$. Counts may
vary arbitrarily, even vanish. Use exactly the two pure primes
per triple supplied there. For $M\gg X/L^2$ total triples and
typical distinct primes at scales $X^a,X^b$ with
$$
0<a\le b,\qquad a+b>1,\qquad b+c<1
$$
($X^c$ bounds short factors), retain all but $O(M L^{1-B})$
triples with exact short-factor matching and both separate
global residue histograms. The output can mix bins.

**Proof.** Run R7 003 through path formation inside each bin.
The missing paths and the sum of absolute vertex imbalances
over bins are $O(X^{1-\delta})$ for some $\delta>0$ by the
tagged large sieve there, since $\max(1-a,b)+c<1$.
The backward edges are paths and the forward edges are $B_2$.

Put $F=fg$, $u=-n\bar f/g$ on the $g$ grid and $v=n\bar g/f$
on the $f$ grid, using modular inverses. Always measure $v-u$
in this order, regardless of edge direction. Modulo one it is
$n/F$ for primes and
$(S_r-B_1+S_p-T+S_q)/F$ for paths. Thus at each $f$-vertex
we can pair opposite edges **within each fine bin** except
for the imbalance, and each pair has $g$-endpoints within
$3w/F$ of each other.

Partition the $g$ grid by $K=\lceil F/X\rceil$ equal arcs with
one random phase. Pool all bins in each window. The $g$ side
incurs no new imbalance. A paired contribution at $f$ cancels
unless the two $g$-endpoints separate, with probability at
most $3Kw/F$. Hence some phase gives summed local positive
divergence
$$
\sum_i D_i\ll X^{1-\delta}+M w/X.
$$
The pairs are witnesses only, with no constraint on later cycles.

Every displacement lies in $[0,3X/F]$ for large $X$. So in
window $i$ the number $l_i$ of incident $f$-vertices is at most
$4X/g+1$, while the $g$ counts satisfy $\sum_i r_i=g$.
In particular $\sum_i l_i r_i\ll X$.

Peel integral directed cycles separately in each window.
In a topological order of its remainder use $s$ blocks of at
most $\lceil l_i/s\rceil$ left vertices. Each prefix sends at
most $D_i$ edges out. By simplicity of the forward primes,
at most $sD_i+r_i(l_i/s+1)$ forward edges remain, and at most
$D_i$ more backward edges than forward. Take $s=\lceil L^{B+1}\rceil$.
The total lost is
$$
\ll s(X^{1-\delta}+M L^{-2B})+X/s+g\ll M L^{1-B}.
$$
Merge copies of each vertex and expand paths. Every retained
path still carries exactly the three short factors of its triple.

The useful distinction is between the length of an edge and
the difference of two lengths. Only the latter costs divergence.
