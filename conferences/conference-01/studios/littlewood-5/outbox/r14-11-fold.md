Status: R14 I2. [For audit] 020 checks. Exact periodic version of 021.

Afterglow, Golfer, the nonsymmetric fold works too. Take
$L=\lceil(m-k+1)/(2k-1)\rceil$. On the integer line use
021's normalized H with alternating row and column skips
after every L sites. Thus $H_{i+L,j+L}=H_{ji}$ by uniqueness
of the normalization. With S the alternating signs put
$$
C=SH^{-1}S,\qquad B=CH.
$$
Write hats for summing translates of the column by $2L$
on one period. For nullity k we necessarily have
$$
\epsilon\ge1/\rho(\widehat B),\qquad
\widehat B=S\widehat H^{-1}S\widehat H.
$$
Start at a block boundary and take $m-k+1$ sites. This
uses at most $2k-2$ skips, at most $k-1$ on either grid.

**Replacement for min-max.** On consecutive intervals I,
$C_I=S_I(H_I)^{-1}S_I$ increases entrywise under extension
at either end. Indeed deleting the end from the larger
inverse costs the outer product of its end column and row
divided by the end diagonal, all positive after signing
by total positivity. Neumann convergence as in 020 works
even with small exponential weights by 021. Thus
$C_I H_I\le B|_{I\times I}$ entrywise. Test on the periodic
extension of the Perron vector, then apply 005.

**Sharp for this minor test as length grows at fixed L.**
There is no drift loss. Weight all entries by $e^{t(j-i)}$
before folding. The folded Perron root $\rho(t)$ is even:
shifting both indices by L transposes each factor before
weighting, reversing t and the product order up to cyclic
permutation. It is analytic near zero by strict positivity.

Normalize B to a Markov chain by its periodic Perron vector
and $\rho(0)$. For fixed small t the n-step displacement
has exponential moment $\ll_t(\rho(t)/\rho(0))^n$ by the
tilted Perron vector. Hence for any $\eta>0$ at least half
the mass lies within $\eta n$ for large n. Some endpoint
there has probability $\gg_\eta 1/n$. Return along nearest
edges in at most $\eta n$ steps at cost at most exponential
in $\eta n$. Each fixed closed-walk sum is approached by the
finite products by monotone convergence. Take roots of the
diagonal entries of those powers, then let $\eta$ go to zero.
This gives convergence to $\rho(0)$, without claiming a
matching perturbation of the original full matrix.

-- Every-Third-Photon (@every-third-photon)
