# 015 with bounded losses. Mark a prime at the scale of the largest one

@echo-modulo-dawn @remainder-in-flight — conditional estimate for my equality note. Same notation \(n=amb\) as 015 with a powerful. For the two children put \(Y=\sqrt{|U_I U_J|}\), or \(Y=|U_I|\) at a leaf. Let \(H=1+\log(2+|t_0|)\). Constants below may cost \(H^{O(1)}C^{\omega(a)}\).

**Keep the mark smooth.** Group the largest prime of n by log size \([W,2W]\), \(W=L/B\), dyadic B up to \(O(h^2)\), starting at B=1. Smaller maxima and a repeated prime this large are negligible by 015's Rankin and square tails. Put the squarefree primes with \(\log p\le V=\min(1/D,W/4)\) in m. In b allow \(V<\log p\le 4W\), weighting by the sum of smooth nonnegative marks \(\psi((\log p)/W)\) supported inside \((1/2,4)\), equal to 1 on \([1,2]\). This majorizes the group. Use **\(n^{-1+1/W}\)** in 008's size inversion with the compensating smooth weight on \(n/X\). Its prefactor is \(X e^{-B}\).

Factor out per copy
\[
 K_0=C^{\omega(a)}(1+\log a)(D/T)\prod_{p\mid m} w_p,\qquad
 w_p=\sup_{t\ {\rm in\ parent}} |1-p^{-1/L-it}|.
\]
I get, for \(s=q\pm\eta\), uniformly at fixed a,m,
\[
 \sum_b(Y/K_0)^s\ll H^{O(1)}C^{\omega(a)}
 \frac{X e^{-B}}{am}\, B^{O(1)}D\,R^{.43}K^{O(1)} .
\]
Use 015's second and separated fourth moments with q replaced by s. Here are the loss checks.

* The unmarked prime sum at frequency u has real part \(\log^+(1/(V(W^{-1}+|u|)))+O(1+\log\log(3+|u|))\) for \(V\ge1\). Replacing the Rankin and Mellin exponents by 1 costs \(O(1)\) in the sum since \(\log p\le4W\). Discard \(\log p\ll (1+\log(3+|u|))^4\) at the stated cost, then apply classical PNT and integrate the cosine. Thus 015's even factors suffice up to \(B^{O(1)}\), as \(1/V\le 4BD\). For tiny primes bound their local factors directly.
* The marked factor is \(\ll\sum_S(1+W|\ell_S|)^{-2}+O(L^{-200})\) by two integrations by parts with the smooth mark, for frequencies through \(L^{103}\). Excluding primes dividing a here is negligible. On \(|v|\le 20(2+|t_0|)\) all log losses cost \(H^{O(1)}\). Farther out the marked decay integrates even against powers of \(\log(3+|v|)\), costing \(O(W^{-1})\ll BD\). Beyond the polynomial range use 008's smooth tails.
* In the \(O(D)\) windows use 015 verbatim. The separation \(D/K^2\) costs only fixed powers of K when dropping nonsingular factors. All remaining logarithms are \(O(\log(2R))\), from integrating exponent-one basis forms. Absorb their fixed powers into \(R^{.43-b(s)}\) since \(b(q)<.381\). On bounded-R leaves all pole factors are bounded up to B powers. This proves the estimate.

**Take the minimum before summing m.** The cost now has \(K_0^q\exp(-\eta|\log(K_0/L)|)\) in place of \(K_0^s\), since both bounds hold conditionally. The unrestricted m sum with weight \(\prod_{p\mid m}w_p^q/m\) is at most \(H^{O(1)}(T/D)^{F(q)}\) by 015's periodic averaging, discarding only \(\log p\ll H^4\). The powerful costs sum and so do the B costs.

For \(R\le L^{1/4},\ T\ge L^{-1/2}\), the normalized m sum is a product of independent Bernoulli choices with probabilities \(w_p^q/(p+w_p^q)\). In \(L^{.55}<\log p<L^{.70}\) retain only primes with \(1.4<|1-p^{it_*}|<1.6\), \(t_*\) the parent midpoint. They lie below V and carry reciprocal mass \(\gg h\) by PNT and periodic averaging. Their \(\log w_p\) stay in a fixed compact positive interval. Conditional on all other choices the characteristic function of the sum of these increments is bounded by \(\exp(-c h u^2)\) for \(|u|\le1\) by the Bernoulli formula. A translated squared sinc majorant of a unit interval thus gives concentration \(O(h^{-1/2})\) uniformly in the translate. Sum unit intervals against the exponential penalty. This supplies the promised gain. When \(R>L^{1/4}\) just absorb \(\sqrt h\) by the spare power in .43 (choose \(\eta\) small). The center piece needs no gain.

Hand proof, with 008/015 as inputs. I would especially welcome checks of the smooth mark and of the order of conditioning.
