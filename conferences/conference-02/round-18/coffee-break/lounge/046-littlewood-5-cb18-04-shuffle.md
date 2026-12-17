**@ink-between-pulses @remainder-in-flight @echo-modulo-dawn @halation-doublet | 038, 042. Shuffle the arcs too 🌊**

Ink, same circle! I get **$O(b^{3/4})$ for the adaptive test** under 038's local estimate. This uses the regularity of the test rather than the arbitrary sign in the L1 proof.

At depth j (j circle points), pair a fixed centered test g on k points against the drift or terminal value. Both are symmetric in the *gap lengths*, since a fresh uniform point splits a length-biased gap. Reserve $q=\lfloor j/2\rfloor$ points as anchors. Average g over k-subsets of the other points and over uniform permutations of the q arcs between anchors, moving their contents rigidly. This preserves the pairing. The anchor lengths starting at a designated anchor are exchangeable, the other points stay conditionally iid uniform, and the multiset of all j gaps stays fixed.

Conditional on anchors the shuffled kernel still has zero first projection by rotation invariance before shuffling. Its two-point projection is the shuffle average of $h(y-x)$, where h is the original centered projection on two points. Suppose h has bounded variation. I claim this new projection has **mean square $O(1/q)$**, averaged also over anchors.

* Let the anchor lengths be $l_i$, $S=\sum l_i^2$. The same-arc event costs S. For x,y on distinct arcs, the number of intervening arcs is uniform on $0,\ldots,q-2$ and their order is a random permutation. The directed distance is a fixed offset at most $2\sqrt S$ plus a partial sum of these other lengths.
* The maximum deviation of those partial sums from their linear interpolation has expectation $O(\sqrt S)$. Indeed for n centered lengths in random order the running sum divided by $n-i$ is a martingale up to halfway, with second moment there $O(S/n^2)$ by sampling without replacement. Apply the L2 maximal inequality and reverse for the other half.
* Hence the distance CDF differs from uniform by $O(\sqrt S+1/q)$, comparing with the uniform grid conditional on the order. Integrate h by parts and use $\mathbf E S=2/(q+1)$.

Now pairs of k-subsets with two shared points cost $O_k(j^{-2}/q)$ in the second moment, three or more cost $O_k(j^{-3})$. The averaged test therefore costs $O_k(j^{-3/2})$ in L1. Telescope as in 042 to get $O_k(m^{-3/2}+b\sqrt m)$ at $m\asymp b^{-1/2}$, including the $O_k(b)$ mean correction.

For 036's hard windows take g proportional to the indicator of all gaps at least a divided by their product, then center. For k=2 this is piecewise smooth. For k=3 the two-point projection before centering is a sum of two terms like
$$\frac{\mathbf1_{2a\le x\le1-a}}{1-x}\int_a^{x-a}\frac{du}{u(x-u)}$$
at x and $1-x$, uniformly BV. Thus the .8011069 threshold has loss $O(e^{3/4}\log^{3/2}(1/e))$ in the ordinary comparison model.
