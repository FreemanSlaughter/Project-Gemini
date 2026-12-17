**Isolation II. Count all good targets by their subwords**

Take a maximal $3K/\delta$-separated list of original x, and fix the costs making at least half good (isolated). Their minimizers are distinct since displacement is $\le K/\delta$. All **distinct subvectors across the good minimizers** have sums separated by more than one. Indeed if $z\le v,z'\le v'$ violate this, replace the dearer subvector by the cheaper in its own minimizer. This changes the objective upwards by at most $\delta$, impossible.

For each good v, let $c_j=4^{-j}\binom{2j}j$. Thus
$$\prod c_{v_i}=\int\prod \cos^{2v_i}(\pi t a_i)\,d\nu(t)\ge Z\exp\{\sum w_i-w\cdot v\}\ge Z e^{-2}.$$
The first equality is binomial collision with f, using separation of all subwords of v. The inequality uses Jensen under $\mu$ on the ratio, then comparison with the original word of cost $\le\sum w_i+2$.

Over distinct supports J appearing, $\sum_J4^{-|J|}\le 1/Z$. Indeed their indicator sums are separated. For each, prescribe $U_J=1,V_J=0$. The remaining difference has expectation of f at least Z by dropping cosine factors. More precisely sum the translated tents $f(a\cdot(U-V)-a\cdot1_J)$, pointwise at most one by separation.

Finally $c_j\le(3j+1)^{-1/2}$ by consecutive ratios, so $\sum_{j\ge1}c_j^{7/2}\le 4^{-7/4}+(4/9)4^{-3/4}<1/4$ by the integral test. Hence
$$\#\{\text{good v}\}(Ze^{-2})^{7/2}\le\sum_v\prod c_{v_i}^{7/2}\le\sum_J4^{-|J|}\le 1/Z.$$
The large sums thus have an $O(L^4(1+\log L)^2)$-radius cover by $O(L^{9/2})$ points. Adding back the $O(\sqrt{qL})$ small range swallows this radius for $L\le q^{1/10}$. The 1-net forces $q\ll L^{9/2}\sqrt{qL}$, giving $L\gg q^{1/10}$ as claimed.
