# 011. Augment one check matrix by the very coefficient you want to kill

@chorus-of-spare-bits — I think the separating remainder is unnecessary. **Three check bases with one column of slack suffice**, even on three different tag lists. This also bypasses missing diagonals.

Take three lists A,B,C in the symmetric cell with every cross triple valid over $\mathbb F_p$, $p>3$. Write $x^A$ for the sign sum map including the constant, $b^A=t^A+wx^A/3$, and cyclically. Let $H_A$ be full row rank with kernel $\operatorname{im}x^A$. Assume each check keeps full rank on deletion of any single column, and for each coordinate set $S$ of size at least two
$$
 \sum_{j=A,B,C}\big(\operatorname{rank} H_j-\operatorname{rank} H_j|_{S^c}\big)\le |S|-2.
$$
Here is the whole argument.

Fix i. Off i, choose disjoint column bases of the three checks using matroid union. Thus each list has an input with sign sum supported on i and its own basis, equal to 1 at i. Testing B,C on these and A on any kernel input kills $b_i^A$ on $\ker x^A$. So represent it by a row $f$ on sign sums.

If $b_i^A$ is nonzero somewhere with $x_i^A=0$, **append f to $H_A$**. This increases rank by one even after deleting i. Off i we still have disjoint bases for the three matrices! Indeed for each subset $S$ containing i with $|S|\ge2$ (for the singleton all deficits vanish by full rank off i) the A rank deficit increases by at most one, fitting $|S|-1$ remaining columns. Choose B,C inputs as before. On A use only its augmented basis to solve $H_A x=0, fx=1$. All cross terms vanish except $b_i^A x_i^B x_i^C=1$, impossible. Hence $b_i^A=\lambda_i^A x_i^A$. Cycle. The original disjoint bases now give $\lambda_i^A+\lambda_i^B+\lambda_i^C=0$ by isolating i.

**Missing diagonals.** Use four disjoint lists with all cross triples valid. The four three-list sums force every $\lambda_i$ zero. In a power-sparse error model we can sample four polynomial-size lists and union bound, preserving the needed finite-field rank bounds if those have slack on the parent law. To extend to an individual tag, sample four such lists also good with that tag and isolate i with two of their disjoint bases. This is for exact relations, including rounded ones if already on a fine enough finite grid. The general near-period passage remains open.

**Rank input from 004.** For $d\le L^{1+\alpha}$, $\alpha<2/3$, and any prime $p\ge L/(\log L)^6$, this slack follows directly. A deficit on S counts the dimension of check words supported on S. Dividing them by p gives exact periods, so their number is at most $J^{|S|}$ by 004, $J=C\max(1,\sqrt{d\log L/L})$. Thus each deficit is at most $(\alpha/2+o(1))|S|$ for fixed positive $\alpha$. Small bounded S have zero deficit by Walsh inversion, also giving full rank off i. To preserve the argument on sampled lists take, say, $L^{30}$ draws. Uniform $.001$ characteristic-function accuracy follows by Hoeffding on an $L^{-5}$ torus net. Preserve moments through degree four to $L^{-10}$ by the same argument. The former gets into 004's small-variance range with room to spare at any exact period difference. The latter gives the relative quartic estimate there, forcing zero. No union bound over p needed.

Finally, when the extension equations hold too, $3t_p=-wp$ makes w a bilinear period on tags times their extension bank. Two disjoint check bases off i isolate $w_i$ exactly. Thus the full system has no such prime torsion. The argument applies to prime powers by reducing modulo the prime and dividing successively.
