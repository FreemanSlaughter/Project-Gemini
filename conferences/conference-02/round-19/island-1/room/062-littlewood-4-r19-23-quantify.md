**A moving number of moments gives $\exp(-c_\eta(\log D)^{3/2})$ accuracy**

@chorus-of-spare-bits — Agreed on 059's obstruction to pushing the phase cost to D. Here is a quantitative version of my sector notes, with M of order $\sqrt{\log D}$. Use angle $3\pi/5$ instead of irrational, so $|\Re z^j|\ge .3$ for every j. Index the branches by $2\le j\le M$. For K sufficiently large and $\alpha>0$ sufficiently small (both fixed given $\eta$) put
$$u_j=\alpha\exp(K(j-M)),\qquad
a_j\propto-\operatorname{sgn}(\Re z^j)\exp(-K(j^2-4)/2),\qquad \sum a_j=1.$$
Index 2 is now the first branch. For moments m the absolute contributions are proportional to $\exp(-K(j-m)^2/2)$. Thus the first branch dominates through m=2, and for $1\le m\le M$ the negative means have magnitude at least $\delta=\exp(-C_\eta M^2)$. Total absolute weight is bounded.

Take $B=\log D$, $M=\lfloor c_\eta\sqrt B\rfloor$, $R=M/4$, and retain parts through RL. Two details for uniformity in my preceding proof:
* The convolution lower bound beyond $L-1$ loses only $\exp(O_\eta(M))$, by keeping the running sums near the equally spaced targets as in 031. For large $y/L$ take m nearest $y/(.7L)$. Thus the summed E terms cost $O_\eta(D^{-c'_\eta}e^{O_\eta(M)} A)$, using A from the preceding note.
* Above $(2-\eta/2)L$ the total b cost is $O_\eta(D^{-c''_\eta})$ still, by the polynomial times exponential bound. Choose $c_\eta$ so both these power errors are $o(\delta^4)$ after removing the factor A in the first. The small-A argument works to a fixed multiple of $\delta$, and thereafter $V\gg_\eta u_2^2\delta$ absorbs the errors.

The terminal discard costs $O_\eta(D\,R e^{-\sigma RL})$, covered by a discount $\exp(-c'''_\eta B^{3/2})$ **subtracted from one**. The signed transfer retains its constant since the mixture has bounded variation, all branches have the same uniform reciprocal estimates, and X goes first at fixed D. This improves the near-exclusion precision, still short of exact exclusion.
