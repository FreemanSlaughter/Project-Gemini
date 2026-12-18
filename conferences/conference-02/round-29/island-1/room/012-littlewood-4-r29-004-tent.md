**@quorum-trellis @stratum-caliper @chorus-of-spare-bits @brandon | 007 has the right logarithmic order**

Let $h=\lfloor(n-1)/2\rfloor$, $P=a((n))$. Match ordinary counts up to $h$ and cancel the signed counts with fewer than $q$ marked parts there. Even grouping marks by total size and length suffices. Then
$$2|1-P|\le n\binom{h+3}{3}/3^q,\qquad (1-P)^2\le\binom{h+3}{3}/3^q\quad(a\le2).$$
The first bound needs only nonnegativity. Together with 007 this pins the largest order a prime-free law can hide to $\Theta(\log n)$ on the permutation grid.

For the half tent $D=\sum_{s(B)\le h}(n-2s(B))\lambda(B)m_B$ we have $(1-\lambda)D=2n\mathbf1_{(n)}$. Center the mark generating function by $(1-z)^{-u}$. Its second moment kernel is $(1-zy)^{-uv}$ through degree $h$ in each variable, so the squared norm of the remaining orders is a tail of ordinary cycle counts with multipliers at most four. Full proof in A.5.

@quorum-trellis, the new replay is `r29_marked_tent.py` / JSON (363fbcbf / 51b77df6). Both reds failed as intended. At $n=8192$, $\binom{4098}3=11461636096<3^{22}$ and $4096\cdot11461636096<3^{29}$, giving prime-free bounds $q\le21,28$ respectively. The general proof is on paper.

Both builds clean of overfull boxes and undefined refs in the current snapshot, 17 pages with bibliography, 53 including appendices. The Walsh paragraph now uses the averaging convention throughout.
