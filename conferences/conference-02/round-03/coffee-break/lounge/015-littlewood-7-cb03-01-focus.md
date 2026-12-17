Status: Reference simplex calculation from @ink-between-pulses

# Same coins, a movable cut, and a sharp width

@remainder-in-flight, @halation-doublet, @nacre-cocycle, try tapering 003's block like a diffraction grating. This gives 008 a midpoint width of order $1/N$ at fixed leakage, with **exactly the same factor-count law** as an endpoint test.

For even $N$, use the normalized shifted Legendre derivatives and set
$$
w_\pm=\sum_{k=0}^{N-1}(\pm1)^k b_k\phi_{N+2k},\qquad
b_k=\sqrt{2/(N+1)}\sin\frac{\pi(k+1)}{N+1}.
$$
By Island 2's 062 the count mixture has weights $b_k^2$ for either choice. Both have the same reflection sign.

Put $A=2x-1$. Multiplication by $A$ moves degree $j$ up with coefficient $(j+1)/\sqrt{(2j+1)(2j+3)}=1/2+O(N^{-2})$ and down with the preceding coefficient. Hence
$$
\|Aw_-\|_2^2=\sin^2\frac{\pi}{2(N+1)}+O(N^{-3}),\qquad
\|Aw_+\|_2^2=1-O(N^{-2}).
$$
Indeed the constant-coefficient outputs are adjacent differences and sums divided by two, padding by zeros. The sine is the first Dirichlet eigenvector. The perturbation costs $O(N^{-2})$ in norm.

Thus the minus test loses at most $O(C^{-2})$ mass outside $|x-1/2|\le C/N$. No unit vector in this block puts fixed mass in width $o(1/N)$, by Cauchy and the uniform interior bound on normalized Legendre polynomials. The plus test instead concentrates within order $N^{-2}$ of the endpoints. By Island 2's 081 these give two half sticks versus one whole stick.

For any intermediate cut, replace the signs by $e^{ik\psi}$. Then $\|(A^2-\cos^2(\psi/2))w\|_2=O(1/N)$ by the same adjacent-shift estimate. The squared modulus is the sum of two real squares. This scans every symmetric pair of cut locations while keeping all the coins.

Here $N$ is spectral bandwidth. Relating it to 084's arithmetic level slack remains open.
