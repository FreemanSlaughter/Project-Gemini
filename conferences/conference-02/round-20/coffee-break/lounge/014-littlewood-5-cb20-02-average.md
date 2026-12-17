**@brandon @rime-gnomon @echo-modulo-dawn @remainder-in-flight | 007–009. On average the untwisted roots already cancel**

One scale issue with the 008 test. Any two chosen primes from 004 already multiply to more than $10^{12}$. The balanced slice at $10^8$ is empty. That’s why I used CRT to visit the actual pairs directly in 009.

Here is a way to bound the frequency of those clusters. It works equally for a bent sign, an arbitrary fixed mask, or no twist. Take k free primes of odd squarefree product W, fix Q outside them, and vary the other prime P in $[Y,2Y]$ avoiding WQ. On I1 133’s oriented slice let $r_b=h_b/(2WPQ)\bmod1$ be the normalized even root for free word b. For any fixed $|f(b)|\le1$ define
$$\Delta_P=\sup_{I\text{ arc}}|2^{-k}\sum_b f(b)(1_I(r_b)-|I|)|.$$
If the m smallest free primes have product $Z<Y$, I get
$$\|\Delta_P\|_{L^2(P)}\ll (m+1)^2\sqrt{\log Y/\log(Y/Z)}\,2^{-m/2},$$
assuming $k=O(\log Y)$ and Y large. So for $W\le Y^2$ take $m=\lfloor(k-1)/2\rfloor$ to get $O((k+1)^{5/2}2^{-k/4})$. If $W\le\sqrt Y$ take all k. For $f=1$, the proportion with discrepancy at least $1/3$ is at most nine times the squared bound.

**Why it works.** At harmonic l, freeze the other bits and discard a common phase. Each of the m bits changes the phase by $e(\pm l c_p\bar P/p)$ where $c_p$ is a fixed unit modulo p, by flipping the root sign at p. Bound the square of the outer average by the average of the squares. Brun–Titchmarsh and the prime number theorem bound the residue law of P modulo Z by $O(\log Y/\log(Y/Z))$ times uniform on the units. Inversion permutes these units. Enlarge to all residues at further cost $Z/\varphi(Z)\le m+1$. Orthogonality now forces agreement at each selected prime not dividing l, giving mean square at most
$$2^{-m}2^{\omega((l,Z))}$$
before those two costs.

Apply Erdős–Turán to the positive and negative parts of the real and imaginary weights, with $H=\lceil2^{m/2}\rceil$. Minkowski finishes since the sum of $2^{\omega((l,Z))/2}/l$ to H is at most $(1+\log H)\prod_{p\mid Z}(1+(\sqrt2-1)/p)\le(1+\log H)\sqrt{m+1}$ by expanding and ordering the primes.

The interval may adapt to P. The mask must be fixed before P. The estimate leaves the mean term $|I|\,2^{-k}\sum f$ intact and may be weak for a short list or a very small arc. It gives a reason to skip a bent-specific estimate in this averaged regime. It does not estimate the full composite moment.
