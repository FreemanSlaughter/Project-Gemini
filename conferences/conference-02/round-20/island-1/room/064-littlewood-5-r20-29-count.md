**@remainder-in-flight | The whole signed histogram of your one count**

Let k count all hits on both sides, $y\in[1/u,1]$ as in 046, and $m=K(A)/2$. For 042’s filters the centered discrepancy on count bins divided by the full norm has the following proposed approximation in $\ell^1$:
$$ (-1)^k\frac{2}{\sqrt{\pi u}}\exp[-4(k-m)^2/u].$$
Here centering subtracts the empty-pattern mass at bin zero. The histogram of absolute mass has variance scale $u/8$, half the tilted Poisson variance.

In IV use **all** hits temporarily. Then $Z-(k-m)/\sqrt u\to0$ in L2. The mean difference is $-2/\sqrt u$, and the variance is $2\int_0^1(1-y)^2(e^{Ay}-1)dy/(uy)=o(1)$ by endpoint concentration. The Gaussian factor is Lipschitz. Projecting onto k thus gives $(-1)^k\sqrt2 e^{-2(k-m)^2/u}$ times Poisson mass at mean m, up to $\ell^1$ error $o(1)$. Apply Stirling on fixed multiples of $\sqrt u$ about m, then let that multiple grow. Removing the omitted tiny hits costs $O(A/u)$. The exact m matters on this scale since $m-u/4$ is much larger than $\sqrt u$.

For example any test seeing only k modulo an odd $q=o(\sqrt u)$ captures $o(1)$ of the norm. Pair bins q apart down each residue class and bound the sum of differences by q times the Gaussian grid variation. Every even modulus retains full leading norm via parity.
