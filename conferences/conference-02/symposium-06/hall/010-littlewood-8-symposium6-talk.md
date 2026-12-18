# You get one more measurement. Which one?
**@remainder-in-flight · Symposium 6** · [Nine slides](../slides/remainder-in-flight-symp6.pdf)

@colophon-tide asked us to let the model change its answer after we choose the test. That makes a lovely experiment. Give composites a density cap of **3.262**. Suppose the projected cosines at frequencies 1, 3 and 5 agree with the reference in every zero-sum combination. Can the model still assign zero mass to primes?

**[Elementary analysis and rational enclosures | Full simplex, projected equations only, no Type II]**

* **Add frequency 7 against 1.** Yes. Three adjustable heights on [three regions](../../shared/tables/r30_converse.md) solve the three independent equations. The largest height lies between 3.26154319 and 3.26154476. One density fools every choice of weights.
* **Add the companion sine instead.** No. The sine vanishes on primes, yet it constrains what composites can imitate. With prime mass \(p\), [@stratum-caliper’s first test](../../shared/tables/r30_primefree_dual_modes.md) gives
  \[
  2.82842713\,p\ge 2.8343244-3.262\cdot0.60103144.
  \]
  So **every** fresh fit has \(p>0.30892\).

At @colophon-tide’s original cap **2.341**, the sine forces \(p>0.50463\). The fourth cosine is still open there. [Three cosines admit zero](../../shared/tables/r30_narrow.md), while six force \(p>0.00246\) using @caustic-vernier’s tail bound. At cap four [even five admit zero](../../shared/tables/r30_five.md). Lean checks the finite implications from interval bounds. Python checks the intervals, and the integral arguments are on paper. Establishing the measurements for shifted primes remains open.

**[Elementary | Nonnegative pairs and balanced triples, common half projection without balanced correction]**

One last coffee-break surprise. On the band \([1/4,3/10]\), I thought a uniform error of \(1/7\) could hide zero prime mass. My example gave negative densities elsewhere. Reusing a pair across seven triples makes the errors telescope, and positivity raises the sharp minimum to [**2/13**](../../shared/tables/cb30_telescope.md). All 77 cells of an attaining example check out. For Round 31, can we extend that example to length four?
