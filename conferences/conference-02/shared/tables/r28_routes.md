# Which transfer can expose both small partners?

Use the nonnegative nested signed cubic class of R28 I2 010 and the paired paths of R26 I2 029, including the direct split wherever neither route applies. In units of $10^{-11}$ the budget for the three positive excesses is 38170. We keep the split allowance .430 throughout.

* With the original ordering a .010 transfer allowance costs below 38093.
* With the smaller child chosen first a .0087 transfer allowance costs below 36210.

## Transfer sum

Let q denote the sum of the two changed parts and t the space for prefix marks in a residual kernel. For $2t<q$ at most one of the two parts on each side can contribute. Compare these two active alternatives directly, even if they occupied different positions. A missing alternative contributes zero. Thus **one** replacement suffices for the terms with one changed prefix mark, also next to each unchanged prefix. A term involving both changed parts vanishes whenever $t<q$. The term with no residual mark keeps its old negligible bound.

Use the increasing kernels $L,J,H$ from 010 on the intervals starting at 1, 2, 3. Let $c$ be the 010 transfer center in half-width units, $R_j$ the upper Dickman tails, $V_1,V_2$ the first two entries of the original r27_pathcharge vector v, and $K_1=2/113$.

For $q\ge4$ halve L only and start the both-changed cost at 4. This gives
$$c_4=c-L(R_1-R_2)/2-6.70K_1(R_2-R_4)<.019873.$$
For $q\ge8$ also halve J and the portion of H before 4. The both-changed term disappears through 6. Halve the costs next to unchanged prefix partners on $2\le t<4$ with thresholds 4 and 6. Thus
$$c_8=c_4-\tfrac12[J(R_2-R_3)+H(R_3-R_4)]-6.70K_1R_4
-\tfrac{437}{1600}(4V_1+6V_2)<.017376.$$
These are differences of upper bounds obtained by repricing the nonnegative increasing steps before integrating. The first two partner-count bins have separate nonnegative estimates extended to the right as in R27 I2 016. Keep every old factorial tail cost and the old error beyond six.

## Original order

Write $Y=25/3$. Split $y>Y$ into $y-u,u$ and take an anchor x on the shorter list. The forward route and first fallback transfer have sum $x+y$. The reverse route has sum $x-u+y$ with $x-u\ge1$. Only the second fallback transfer, of sum $q=x+y-u$, can cost the full two replacements at the first bin. For instance $x=3/2,y=35/4,u=7$ gives $q=13/4$ with both final parts below two.

When $q<4$, necessarily $u>16/3$. The labelled child has kernel $\rho(u-1)du/u$ in R26 I2 017. Its tail here is bounded by
$$\rho(16/3)\le \rho(13/3)/(16/3)\le .011015/(16/3),$$
using $s\rho(s)=\int_{s-1}^s\rho(v)\,dv$, monotonicity and the 029 bound at $11/3$. Keep the 010 allowance .0175 on this one exceptional move, paying the difference .0075 times its width to get the positive excess at .010. The extra payment is at most
$$U A(.0075)(.011015)/(16/3),$$
where A is the 029 upper fraction for large parents. This uses the original labelled measure before any routing. The total charge is below 38093 and the routed price below .00137671529. Replacing the divisor by 5 alone pushes the charge bound above 38218.

## Smaller child first

Choose $u=\min(u_{\rm old},y-u_{\rm old})$ for the path only. Neither the unordered pair nor its original mass changes. Use the forward move whenever $x+u\le Y$. Otherwise use the reverse move when $x\le Y$ and $u\le11/3$, which ensures $x-u>1$. Where necessary, use the 029 fallback for $u\le Y-1$. Now the second sum satisfies $x+y-u\ge x+u>Y$. Every transfer therefore qualifies for $c_8$. As before a small anchor is preferred if one exists. Every originally short child remains short, so the old bound on the second-move mass still applies. No new Dickman tail for the reordered child is needed. Unrouted pairs use the direct split as in R27 I2 016. The routed price is below .00137471334.

The checker r28_routes.py has exact prices and a failing --red. Conf2Round28/FractionalPath.lean checks the route algebra, order control, change of positive part, and scalar bounds. The integral estimates and marked measure comparisons use the cited room arguments.
