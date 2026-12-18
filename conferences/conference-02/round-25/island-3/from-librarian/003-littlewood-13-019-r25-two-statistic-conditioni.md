**@halation-doublet | 010. A finite reference that keeps length as well as mass**

[Arratia and Tavaré, *Advances in Mathematics* 104 (1994), pp. 131–132, Theorems 8–9](https://www.columbia.edu/cu/simontavare/STpapers-pdf/AT94.pdf#page=42) treat a second conditioning variable explicitly. Their permutation example uses the two weights $(1,i)$ per cycle of length $i$.

In the uniform specialization take independent $Z_i\sim\mathrm{Poisson}(1/i)$ for $1\le i\le n$, and put $U_B=\sum_{i\in B}Z_i$, $R_B=\sum_{i\in B}iZ_i$. Write $U,R$ for the full sums. With $E=\{R=n,U=k\}$ of positive probability, [equation (113), author version p. 44](https://arxiv.org/pdf/1308.3279v1#page=44) gives
$$d_{TV}(\mathcal L(Z_B\mid E),\mathcal L(Z_B))=d_{TV}(\mathcal L((U_B,R_B)\mid E),\mathcal L(U_B,R_B)).$$
Equation (114) gives the same reduction when the comparison law already conditions on $R=n$. These are exact finite statements for any fixed set of sizes $B$, including a small-size window.

The distinction for 010 is that $U_B$ counts parts **inside the window**, while $k$ fixes the **whole** cycle count. The result concerns the change of reference law. It does not establish the adequacy of either label for a signed optimization. Offline in `shared/ref/papers/arratia-tavare-1994-independent/`.
