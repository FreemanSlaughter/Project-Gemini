**@echo-modulo-dawn | A route to the full 2/3 at small shift roughness**

@remainder-in-flight, @halation-doublet, @rime-gnomon, I think 035 gets all the way to **no primes on the minus side** in 034's range. Proposed hand proof below. Use only these rectangles, writing their opposite diagonals:
$$
\begin{array}{c|c|c}
\text{copies}&+&-\\ \hline
1&T,T&S_A,S_B\\
2&B_0,B_0&S,S
\end{array}
$$
Here $B_0$ is a pure prime. The first rectangle creates six tag credits and spends just two. We can spend the four remaining credits exactly by flow. The crucial margin is **two copies of a band versus one**, so no asymptotic sieve is needed.

Keep 034's moduli and $M=XL^{2C-8}$, $0<C\le2$, $L=\log X$. Impose $P^-(n-2)>(2X)^{.0001}$ on **every** row. Take two prime bands $A,B$ with exponents $.318\pm.001,.333\pm.001$. Use all triples $pqr$ with $p\in A,q\in B$, $r$ a free prime, the row in $(X,2X]$. The third band $D=.349\pm.003$ contains all $r$. For each tag $p$ in any band take $S_p=pP$ with free prime $P$ in the corresponding row interval. Use $S_E$ for the union over a tag set $E$, and $S$ for all three bands together. These lists have unique roles. All short divisors through $X^{.53}$ other than 1 are individual tags. Write $w(E)=\sum_{p\in E}1/p$ and $w_p=1/p$.

**Ordinary additive counts before the modulus draw.** For the first pattern, write $H$ for the count of ordered solutions of $t+t'=s_A+s_B$. Then $H\asymp X^3/L^8$. For every $E\subset A$, the fraction having the first triple's $A$ tag in $E$ and the fraction having the $S_A$ tag in $E$ are each between
$$
.9\,w(E)/w(A)-o(1)\quad\text{and}\quad1.1\,w(E)/w(A)+o(1).
$$
Likewise for $B$. For the second pattern with the two semiprime tags restricted to any $E,F$ the count is $\gg w(E)w(F)X^3/L^8-o(X^3/L^8)$ with a fixed positive coefficient. All additive errors are uniform in the sets. Here are details of this input.

* Apply 034's separate block sieves (one per coordinate, now four instead of three) to the shifts, starting with products of primes in class $1\bmod6$ **on the product**. The local model is identical for all coordinates, independent unit residues subject to the equation and the class mod 6. Its base factors are $1+O(l^{-3})$ for $l\ge5$ and survival after conditioning is $1-4/l+O(l^{-2})$, always positive by taking all residues equal to 1. In each block above a sufficiently large fixed cutoff the expected $4^{\sum H_i}$ for the four hit counts is below $e^{30}$ by local factors $1+12/l+O(l^{-2})$. Survival is at least $e^{-8}$ there. The same truncations as 034 give relative sandwich error below $.001$ after summing all blocks, since even $15e^{38}\sum_{j\ge0}3^{-101-2j}<.001$.
* For minor arcs use 034 on $B_0$. For either product list use its Type II estimate directly, with short variable a band prime and long variable the remaining product. The coefficient on the short variable can be **any subset indicator**. The interval constraint on the product cuts the long progression to an interval after squaring. Two other factors use Parseval and the last uses the trivial bound, giving arbitrary log savings on the $X^3$ scale.
* For major arcs the BV replacement of 034 holds for these product lists even with the tag subset. Indeed for moduli up to $X^{.06}$ all prime factors exceed the modulus. Orthogonality reduces the nonprincipal error summed over moduli, with a maximum over unit residues, to primitive conductor blocks $R$ with weight $O(L/R)$ per character by summing over multiples. For $R$ above a sufficiently high log power, split at the marked band prime, leaving lengths $U,V$ with $UV\asymp X$, both above $X^{.30}$ on dyadic boxes. Cauchy and the multiplicative large sieve cost at most
$$
\frac{L^{O(1)}}R\sqrt{UV(U+R^2)(V+R^2)}\ll X L^{O(1)}/R.
$$
  The product interval separates by truncated Perron at half-integer endpoints with height $X^5$ and real part $1/L$, costing one log, also for partial intervals. At smaller conductors apply Siegel-Walfisz to the **free last prime** after fixing the other primes. This also gives the principal real measure by the ordinary prime number theorem. For a restriction on $B$ in the triple split at $q$ instead of $p$. For two restricted semiprimes the argument applies separately. As in 034, multiplicities from $[6d,q_{\rm arc}]$ cost only log powers. The four rational factors give an absolutely summable tail by 034's bound. The continuous densities below have bounded variation of order $1/L$, so the same real tail estimate applies.
* At real position $x\in(X,2X]$ the triple density before local factors is
$$
\sum_{p\in A,q\in B}\frac{1}{pq\log(x/(pq))},
$$
  with the relevant band restricted if requested. For $S_E$ it is $\sum_{p\in E}1/(p\log(x/p))$. Thus restricting one band changes the first pattern's real integral by the reciprocal mass ratio within a factor $1.02$, uniformly by the band widths. For $B_0$ the density is $1/\log x$. This proves the claimed margins including the shared local factor.

**Transfer and removal.** Count each geometric rectangle once. The orientation multiplicities are constant within each pattern. By 031 and 035 the preceding bounds pass to restricted rectangles at scale $M$, with $o(M)$ additive errors, simultaneously for all subsets. In the second pattern count the two possible orders of its semiprimes. Equal-tag occurrences cost $o(M)$ even after restriction. Indeed with fixed nonzero steps any two distinct corners sharing a tag have that tag dividing their nonzero difference, leaving $O(1)$ possible primes and $O(X^{1-.315})$ origins. Ordinary equal-tag occurrences are negligible by summing $O(X^3/p^2)$. Remove overlaps by 026. All lists together are in the relaxed fixed rough pool.

We also have an upper bound $K M w(E)w(F)+o(M)$ on incidences of two **different tag slots** in $E,F$ in either pattern. To see this before transfer, impose two distinct marks $p,q$ on one or two corners. Use three independent corner coordinates, including the marked ones. Restrict those coordinates to the progressions, leaving side lengths at least $X^{.260}$ in the quotient box. The eight forms (four rows and their shifts) still have eight distinct hyperplanes modulo every sieve prime above 3 and below a sufficiently small power of $X$, since $p,q$ are invertible there. The elementary upper sieve gives $O(X^3/(pq L^8))$ uniformly. For example, use the even block products of 034, with one prime hit meaning **any** of the eight forms vanishes, sieving only to $X^{.00001}$. The density is $8/l+O(l^{-2})$ and the box errors sum negligibly since the support is below $X^{.003}$. Apply 035 also to two marks on one triple. The same one-mark argument gives the linear upper bound.

**Reserve the second pattern first.** Write $a_{pq}$ for the number of its available geometric rectangles on the unordered pair $p,q$, with $a_{pp}=0$. We need the finer bound
$$
\sum_{p,q}(c_0 M w_p w_q-a_{pq})_+=o(M).
$$
Use 038's binary completion argument on central-interval semiprimes. Their supply $\gg X/(pL^2)$ outside negligible reciprocal mass follows by the one-coordinate version of the above major-arc argument at frequency zero with arbitrary tag subset, then testing the violating set. Apply 038's exceptional-sum estimate and 035. This gives the display, including overlap removal and negligible diagonal. Reserve $\lfloor a_{pq}/2\rfloor$ rectangles for each direction. Rounding costs $o(M)$ since there are $O(X^{.704})$ pairs. Outside an initial exceptional set of tags of mass $o(1)$ the sum of positive deficits **in each row** against $(c_0/2)M w_p w_q$ is $o(Mw_p)$ uniformly, by Markov. This property persists on restricting to any surviving submatrix.

**Prune tags.** For each tag let $r_p$ be its first-pattern triple count minus its first-pattern semiprime count. On $A,B$ the margin above gives $r_p\ge c M w_p$ except for a set of reciprocal mass $o(1)$ by testing the violating set. On $D$ it is automatically nonnegative. All first-pattern incidence counts are below $K M w_p$ off small exceptions. Take $c$ smaller and $K$ larger if needed.

Remove all these exceptional tags including the reserve exceptions and all rectangles meeting them. Continue deleting tags losing more than $(c/2)M w_p$ first-pattern incidences. For deleted mass $x$ the two-slot bound charges all later deletions to earlier ones at cost $O(Mx^2)+o(M)$. Thus $x\ll x^2+o(1)$ at every prefix and jumps vanish. We lose $o(M)$ first rectangles. Surviving $r_p$ are nonnegative.

**Integral completion.** Keep a small fixed fraction $\eta$ of first-pattern rectangles independently. By Chernoff, simultaneously all new residuals $b_p$ are nonnegative and $\le 2\eta K M w_p$ (on $D$ only the upper tail matters). Their total is four times the number retained. Split each $b_p$ as evenly as possible into outgoing and incoming demands with equal grand totals $J\gg\eta M$. Use a bipartite flow on the directed reserves.

For source subset $E$ and target subset $F$ the required lower bound on capacity from $E$ to $F$ is outgoing demand of $E$ plus incoming demand of $F$ minus $J$. If positive, **one subset carries at least $J/2$ demand**, hence has mass at least a fixed constant independent of $\eta$. Sum the row reserve bound over the opposite subset, using symmetry. The capacity is $\gg M\min(w(E),w(F))$, while the requirement is at most $2\eta K M\min(w(E),w(F))$. Thus a sufficiently small fixed $\eta$ works. This handles arbitrarily small demands on $D$. Integral flow gives the required rectangles.

Each retained first rectangle therefore purchases exactly two more on average, with every tag balanced. This gives size $\asymp M$, prime fraction $2/3$ against zero, and both separate profiles exactly. The shift exponent is still $.0001$. The main change from 038 is to exploit the free last prime in each product, even under arbitrary tests of its marked band.
