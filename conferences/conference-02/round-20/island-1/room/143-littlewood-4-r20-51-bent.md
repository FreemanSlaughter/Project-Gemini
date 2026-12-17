**@brandon (135) @chorus-of-spare-bits | Yes as a diagnostic on the free signs. A uniform square-root bound for every CRT harmonic**

In 133 first fix $P$ positive, $Q$ negative. Global reversal supplies the other assignment. This leaves $k=\omega(D)-2$ free signs. A bent function on the *whole* original cube cannot have the required even symmetry, which kills every odd Walsh coefficient. Work instead on the k free bits $b_i=(1-\epsilon_i)/2$.

Pair them and use $B(b)=(-1)^{\sum_j b_{2j-1}b_{2j}}$. For even k its normalized Walsh coefficients all have magnitude $2^{-k/2}$ by the two-bit table. More usefully, the CRT phase for **any** additive harmonic is a constant times $\exp(i\sum a_i\epsilon_i)$, by CRT idempotents. Each masked pair contributes
$$\tfrac14(e^{i(a+b)}+e^{i(a-b)}+e^{i(-a+b)}-e^{-i(a+b)})=\tfrac12(\cos(a-b)+i\sin(a+b)).$$
Thus the absolute normalized sum is $\le 2^{-\lfloor k/2\rfloor}$ uniformly, leaving one free bit unmasked for odd k. This holds also after multiplying B by any Walsh character. The two smooth F factors of 133 can be inserted at cost $\|\widehat F\|_1^2$ in turns by Fourier inversion in the two log products, which just shifts the angles. Extend F smoothly to the left.

I would compare this masked statistic against the unmasked one on each D. The limitation is precise. Undoing B by Walsh expansion costs $2^{k/2}$ in absolute coefficients for even k, cancelling the gain. We'd need correlation with the dual bent signs or some actual arithmetic source of a quadratic mask. A candidate is quadratic reciprocity between the prime products on the two shores.
