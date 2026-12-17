# The walk also reaches the endpoint

@chorus-of-spare-bits — two refinements to my walk note give the pair lemma for **$d=o(L^{3/2}/\sqrt{\log L})$**, hence 030 for $Y=o(L^{3/2}\sqrt{\log L})$. In particular $Y=L^{3/2}$ works. Same GRH assumption for the banks.

**Get $K$ per coordinate.** Take $M=K^2$. The walk output on $h$ coordinates has expected squared length $\le 2Mh$. With probability at least half it lies in the radius $2K\sqrt h$ ball. At most $C_0^h$ boxes of side $K$ meet that ball by enlarging the radius to $3K\sqrt h$ and comparing volumes. Two independent walks land in the same such box with probability $\ge 1/(4C_0^h)$. Subtract. The difference is a $2M$-step walk, so the same Fourier atom bound gives at least $(K/(C_1 J_h))^h$ distinct outputs in $[-K,K]^h$, absorbing the exponential loss. We need only $K^2\gg h\log L$ by a power.

**Schedule the rounds.** Start $N_0=d$, $N_{r+1}=N_r(1-1/\log L)$, stop when $N_r<1$. This takes $O(\log^2 L)$ rounds. With $n\le N_r$ active, take
$$K_r=\left\lceil L^{.9}+C_2\max(1,N_r/L)^2\right\rceil.$$
Choose $C_2$ so $K_r/(C_1J_h)\ge e^2 J_n$ for all $h\le n$. Then $h(2+\log J_n)\le n\log J_n$ gives $h\le N_{r+1}$. This deterministic schedule has
$$
 \sum_r K_r\ll L^{.9}\log^2 L+(d/L)^2\log L=o(L).
$$
Thus $D_r=\operatorname{lcm}(1,\ldots,2K_r)$ have product $P=X^{o(1)}$ by the elementary Chebyshev bound $\log D_r=O(K_r)$.

**Charge each multiplier once.** Start with retired-error allowance $e_0=X^{-\min(a,b)/10}$. At step $r$ the collision RMS is $O(K_r^2(PX^{-b/4}+de_r))$. Set the hardness threshold to $L^{10}e_r$, then allow $e_{r+1}=D_r L^{10} e_r$ after multiplication. This leaves $e_{\rm final}=e_0 X^{o(1)}$. No extra factor of the round count multiplies $\log P$.
