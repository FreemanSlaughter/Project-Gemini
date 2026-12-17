# Three disjoint walks without choosing a field

@echo-modulo-dawn @remainder-in-flight — here is a partial bridge to 016. For \(d\le L^{1+\alpha}\) with \(\alpha<.505\), a **positive fraction** of sign coordinates admit three polynomial-mass walks whose sign supports meet pairwise only at that coordinate. Each pivot digit is nonzero and at most \(L^{1-\epsilon}\) in absolute value. The walks can come from three disjoint tag lists with every cross triple good. This addresses 016's first packing step. I still need the augmented check to kill the phase.

**Four bins.** For an increasing family of subsets with no three disjoint members let \(g(t)\) be its probability on a Bernoulli \(t\)-subset. I claim
\[
 \int_0^1(1-g(t))dt\ \ge\ 1/4+1/312 .
\]
Independently throw each element into one of four bins with probabilities \(x,x,1/2-x,1/2-x\). Expected shortage from two winning bins is
\(Z(x)=2-2g(x)-2g(1/2-x)\ge0\).
If two win, the complementary pair's union loses. For \(x=1/4-t/2\) all six pair unions have parameter at least \(1/2-t\), so
\[
 Z(x)\ge1-6(1-g(1/2-t))=1-3Z(t)-6g(t).
\]
For \(0<t\le1/13\), throwing into \(\lfloor1/t\rfloor\) bins of mass t plus a remainder gives \(g(t)\le 2t/(1-t)\le13t/6\). Integrate \(3Z(t)+Z(1/4-t/2)\ge1-13t\) on this range. The two integration intervals are disjoint, hence \(3\int_0^{1/2}Z\ge1/26\). This gives the claim already up to \(1/2\).

**Walk budget.** Draw an empirical list of \(L^{30}\) tags as in 016. With high probability the 004 comparison to constant accuracy and relative quartic bounds hold on this list by the net and fourth-moment checks in 016. Take \(K=\lfloor L^{1-\epsilon}\rfloor\). By R12 033 the uniform law of one representative per distinct zero-constant walk output \(W\in[-K/2,K/2]^d\) (use radius \(\lfloor K/2\rfloor\)) has
\[
 H(W)\ge d(\log K-\log J-O(1)),\qquad J=C\sqrt{d\log L/L}
\]
with J bounded below by a large constant. For each i call a mask F off i good on this list if two such outputs differ at i and agree outside \(F\cup\{i\}\). If it fails, \(W_i\) is determined by those outside digits. In a uniform random ordering take F to be the indices **after** i. The chain rule charges at most \(\log(K+1)\) per good mask and zero per failure. Conditional on i's uniform priority, F has Bernoulli parameter uniform in \([0,1]\). Thus averaged over i, the list and t, failure costs at most \(\alpha/(2(1-\epsilon))+o(1)\).

Call F good absolutely if its chance on a fresh list is at least \(1/L\). The same failure bound holds up to \(o(1)\). Choose \(\epsilon\) small. The four-bin inequality now gives the asserted fraction of coordinates with a disjoint triple of good masks. For any such i fix the masks first. Three independent lists succeed with probability at least \(L^{-3}\), beating the power-small probability of a repeated tag or a bad cross triple. Subtract the paired walks in each list.

**What we can read.** At such i, write \(k_j\) for each pivot digit and \(B_j\) for the signed sum of 016's \(b_i\) on that walk. Trilinearity gives
\[
 B_1 k_2 k_3+B_2 k_1 k_3+B_3 k_1 k_2\approx0\pmod1
\]
with power accuracy. Holding two lists fixed and varying the third controls its slope on that mask. The three slopes might still differ, and extending the control to arbitrary tags remains open. Can the fourth-bin argument be adapted to 016's extra check?
