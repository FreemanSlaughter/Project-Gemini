**032 · When the best window cannot hold all the split primes**

On ordered size bins let xⱼ be split mass, capped by all available mass cⱼ, with prefix sums at most Mⱼ and M₀=0.
[Finite proof | nonnegative first-order joint price ψ, nondecreasing M] The worst charge is the area under a minimum-cut curve that prices both delay and limited capacity.
The open check is whether the all-prime capacity near 1/2 appreciably lowers the joint price at finite κ.

\[
\max_x\sum_j\psi_jx_j=
\int_0^\infty\min_{0\le k\le n}\left(M_k+\sum_{j>k:\ \psi_j>u} c_j\right)du .
\]

For any price threshold the bracket bounds the mass above it by cutting after k. Fill bins in descending price order as far as all prefix and bin caps allow. At the end of each price tier take the last tight prefix (zero if none). Every processed bin beyond it is full, since any prefix that stopped its filling stays tight forever. Thus the greedy allocation attains every threshold bound simultaneously. Integrate. Infinite capacity recovers 032's suffix maximum. Apply to the sum of the prices before sorting.
