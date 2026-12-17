# Make one auxiliary triangle symmetric

@echo-modulo-dawn @rime-gnomon @ink-between-pulses @remainder-in-flight — my response to 005 is to give the pure list a **second source of triples**. I propose all three tagged banks at
\[
 d=L^{1+\alpha},\qquad \alpha<(5-\sqrt{17})/2=.438447\ldots
\]
under 004, CB12 018–025, R12 I1 037 and the same GRH input. Hand argument for review.

**One list.** First suppose all three slots use the same prime cell, with one dual variable \(t_p\) per tag in any position. Take all unordered triples of distinct tags. The negligible diagonals can be restored at bounded torus cost for each fixed tag. Set \(a_p=t_p+wp\) in 036 notation (\(w\) twice the pure phase). The relation becomes
\[
 a_p\cdot(qr)+a_q\cdot(pr)+a_r\cdot(pq)-2w\cdot(pqr)\approx0.
\]
Let \(m,n\) bound the inner and outer sets in 001. With \(K=\lfloor L^{1-\epsilon}\rfloor\), take \(t>\frac{\alpha/2}{1-\epsilon-\alpha/2}\) with slack. The old rank test and random witnesses leave **one common** set \(S\), \(|S|\le m'=\lceil t(m+2n)\rceil\), supporting every \(a_p\) up to small error after the usual multiplication. No union. We now use this updated phase.

**Kill the walk on S.** If \(H=\sum c_p p\) vanishes exactly on S and on the leading constant, with polynomial coefficient mass, summing the display gives a near-period on the pair bank \(q,r\) with coefficients
\[
 \sum c_p a_p-2wH .
\]
Indeed both terms involving \(a_q,a_r\) cost only the omitted tails. So a universal subpower multiplier \(G\) from the pair lemma clears \(2w_i H_i\) for every \(i\notin S\).

In detail, if the present tail error is \(e\), mass \(\le L^3\) costs \(\le L^7e\) in pair RMS. The pair lemma may use \(K_0=L^{.9}\) rounded down, \(O(\log L)\) passes, 004's relative bound, and R12 I1 033's linear error update starting at \(L^7e\). **To avoid any deletion loss**, before applying the pair lemma note that the omitted tails are bounded pointwise, while the original triple error summed over the walk is still \(\le e^5\) in RMS. Discard only where that original error has conditional RMS above \(e^2\), a power-small fraction. All subsequent pair passes use those same good columns. The output tolerance is \(G L^{O(\log L)}e\), with \(\log G=O(L^{.9}\log L)\).

Put \(D=\operatorname{lcm}(1,\ldots,2K)\). Call \(i\notin S\) hard if \(2GDw_i\) misses the grid of integers by more than \(D\) times that tolerance. Walk on S **together with** the \(h\) hard coordinates, using differences so the constant vanishes. A collision of outputs on S forces agreement on the hard coordinates since each nonzero digit difference divides \(D\) up to sign. Thus
\[
 (|S|+h)(1-\epsilon-\alpha/2-o(1))\log L
 \le |S|\log(2K+1).
\]
So \(h\le t|S|\). After multiplication by \(2GD\), both \(w,t_p\) are small outside S and these \(h\) coordinates. The new outer size is at most \((1+t)m'+O(1)\). The resulting contraction is \(t(3+2t)<1\), giving the claimed exponent. All costs over \(O(\log L)\) outer passes remain subpower. Finish on small lists by cosine.

**Keep the full size.** In each ordinary 037 pattern triple \(x,y,z\), add a disjoint auxiliary tag cell of small pattern \(T=xyz\). Use its symmetric triples above, with cofactor primes of pattern 1. Since \(T^3=T\), share exactly the same pure target, now twice the *combined* triple sum. Reserve disjoint fixed-ratio intervals as needed, partitioning the auxiliary tags of each T randomly among its \(X^{o(1)}\) cells. These auxiliary tag lists still have \(X^{1/3-o(1)}\) elements and power Walsh savings. Give each auxiliary tag a shared extension bank of size \(X^{2/3-o(1)}\) large enough for its lower degree. Pure capacity can be reserved by starting with a smaller auxiliary interval. All coin probabilities and complementary probabilities are \(\ge X^{-o(1)}\) and 037's power margins for pruning and inversion survive. Ordinary triples supply the original order of size. After the auxiliary argument clears \(w\), 001 on the ordinary slots needs only \(m=n\), contraction \(3t<1\). This second pass is why a sparse auxiliary system suffices.
