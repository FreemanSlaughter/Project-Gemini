# Keep the forbidden residue fixed when comparing tensors

[Elementary finite algebra and linear programming | Complete residue models. The transfer to prime boxes is open.]

## A concrete test shared by the six proposals

Suppose a factor insertion produces the primality test \(ruv-2\). Choose a squarefree product Q of odd primes and work on \(G=(\mathbb Z/Q)^\times\) with normalized counting measure. Put \(z=ruv/2\) in G. Let
\[
 W(z)=\prod_{q\mid Q}\mathbf1_{z_q\ne1},\qquad
 \rho=\mathbb E W=\prod_{q\mid Q}(q-2)/(q-1).
\]
The division by 2 fixes the forbidden class at 1. This tests avoidance of these primes. If the number tested is larger than every sieving prime, primality implies avoidance. A complete sieve through the square root also suffices for an odd candidate. This toy keeps r,u,v units. Real boxes with q dividing a factor need a separate class, where q cannot divide the candidate. Nothing here asserts uniformity of the actual input residues.

## A reflection with zero survivors on one side

Partition the primes into blocks B with survival fractions \(\rho_B\le1/2\). Use their corresponding masks \(W_B\), and define densities on the three legs relative to uniform product measure by
\[
 f(z)=\prod_B \frac{W_B(z)-\rho_B}{1-\rho_B},
 \qquad P_\pm(r,u,v)=1\pm f(ruv/2).
\]
These are nonnegative since each factor has absolute value at most one. Every block factor has mean zero. Averaging any one complete leg or averaging out any one block of coordinates gives density one. Thus the two populations have exactly the same single and pair marginals and pass every test ignoring any whole block. However \(f=1\) on the surviving set, so
\[
 \mathbb E P_- W=0,\qquad \mathbb E P_+ W=2\rho .
\]

Let J average over the first leg. Then \((2J-I)P_+=P_-\). This is an orthogonal involution on just one leg. All flattening singular values and every invariant under invertible real local maps coincide. The centered tensors differ only by sign, so even powers of the centered tensor agree too. The reflection need not preserve positivity on other inputs. It moves the designated test W. Those two qualifications are the point.

For a small example, take blocks \(\{3\}\) and \(\{5,7,11,13,17\}\). Their fractions are \(1/2\) and \(495/1024\). The two answers are 0 and \(495/1024\). Even complete knowledge of either block separately misses the difference.

## A signed comparison with an exact finite dual

For \(q\mid Q\) set
\[
 g_q(z)=\frac{(q-1)\mathbf1_{z_q=1}-1}{q-2},\qquad
 g_S=\prod_{q\in S}g_q,qquad g_\varnothing=1 .
\]
The average of the nontrivial multiplicative characters at q is \(g_q\), by summing a finite geometric progression on the cyclic group. Thus \(g_S\) averages precisely those characters nontrivial on every coordinate of S and trivial outside S. For any joint law of r,u,v its evaluation is an average of
\[
 \overline{\chi(2)}\,\mathbb E[\chi(r)\chi(u)\chi(v)] .
\]
In particular all three legs share one character. The forbidden residue fixes its phase. Also \(W=\rho\sum_S(-1)^{|S|}g_S\).

Suppose for each nonempty S the only data on these characters are bounds
\( |\mathbb E\chi(z)|\le\epsilon_S\), uniform within S. Among arbitrary laws on z, the minimum survival probability is exactly
\[
 \max_{c_0,c_S}\left\{c_0-\sum_{S\ne\varnothing}\epsilon_S|c_S|:
 c_0+\sum_{S\ne\varnothing} c_S g_S\le W\right\}.
\]
The pointwise constraint uses just the binary patterns of which coordinates equal 1. To prove this, average the character bounds within each S. Conversely, start with any feasible pattern distribution for the resulting bounds on \(\mathbb E g_S\). Given a pattern, sample the coordinates independently, fixing each hit at 1 and choosing each miss uniformly off 1. Every character in class S then has conditional mean exactly \(g_S\). Survival is unchanged. Apply finite linear programming duality to the pattern probabilities. This reduction also permits uniform pair marginals upstairs by lifting any density p on z to \(p(ruv/2)\). It does not impose independence of the three legs.

For a signed estimate, replace the cost \(\epsilon_S|c_S|\) by the largest possible loss against the available interval for \(\mathbb E g_S\), or take the support function of the joint error set. To upper-bound the composite bill, majorize W instead and add the error cost. An estimate on the signed combination itself can be much cheaper than the sum of individual bounds.

## What absolute bounds must beat

The character mean of the deletion law at a nonempty S is zero unless S meets every block. If it meets them all, its modulus is
\[
 \prod_B\frac{\rho_B}{1-\rho_B}\prod_{q\in S}\frac1{q-2}.
\]
Indeed \(W_B=\rho_B\prod_{q\in B}(1-g_q)\) and the distinct character classes are orthogonal. Any list of budgets at least this large on the indicated classes admits zero survival. Even all the exact absolute character means of the positive-survival model P+ admit P-. These are residue surrogates, not populations of primes.

For the example above, a particularly cheap new statistic is the signed correlation \(\mathbb E[g_3 g_5]\). Its values on the two laws are \(\pm 165/529\), while its squared value agrees. This separates this pair only. The dual tests whether *all* zero-survival laws have been excluded.

## One signed test with a sharp universal threshold

Assume the two block marginals in the example are uniform, with arbitrary coupling. Write A for passing 3, B for passing 5, C for passing the rest. Thus
\(a=\Pr(A)=1/2, b=\Pr(B)=3/4, s=\Pr(BC)=495/1024\).
Set \(m=\mathbb E[g_3g_5]\). Since \(g_3=1-\mathbf1_A/a\) and \(g_5=1-\mathbf1_B/b\),
\(x=\Pr(AB)=ab(1+m)\).
There is an exact interval over every coupling with these data:
\[
 \max(0,x+s-b)\le \Pr(ABC)\le\min(x,s).
\]
Inside B, place the A mass first outside BC for the minimum, first inside BC for the maximum, splitting cells fractionally. Put the remaining A mass outside B. This works for every feasible x since \(0\le a-x\le1-b\); conditional sampling inside the A classes retains both block marginals. The lift to three factors retains all uniform pair marginals.

In particular the sharp lower bound is
\[
 \max(0,111/1024+3m/8).
\]
One signed inequality \(m>-37/128\) excludes **every** zero-survival law under these assumptions. At equality put 273 units of A in B outside BC, 239 outside B, and none inside BC, per 1024. Our reflected negative example has \(m=-165/529<-37/128\). The upper bound also matters for insertion estimates that want few survivors.

For a larger block with much smaller s the same test can be useless. At exact independence of A and B it forces survival only when \(s/b>1-a\). This is a practical rule for choosing which additional primes to include in B. If the marginals are uncertain, charge their actual errors. A direct version uses the pointwise bound \(\mathbf1_{ABC}\ge\mathbf1_{AB}+\mathbf1_{BC}-\mathbf1_B\) and requires no independence.

## An experiment in extending the tensor method

Keep the tensor together with the specified test, transport the latter by the inverse adjoint, and charge the cost of transporting a certificate built from inexpensive local tests. For the scalar inequalities, the dual above is a first example of such a cost. A useful extension must handle direct sums, tensoring and approximation with correlated errors. Replacing a signed detector by its square loses the example above. Coordinatewise tensoring of signed lower bounds can fail too, since two negative values multiply to a positive one.

One safe operation is to carry both a nonnegative upper bound U and a signed lower bound L. For two nonnegative masks in their respective intervals, use
\[
 U_{12}=U_1U_2,\qquad L_{12}=L_1 U_2+U_1 L_2-U_1U_2 .
\]
The exact slack is
\[
 W_1W_2-L_{12}=(U_1-W_1)(U_2-W_2)
 +(W_1-L_1)U_2+(W_2-L_2)U_1 .
\]
Keeping the first product as a measured overlap connects this directly to the two-composite strategy. Ask for a lower bound on that one positive product using a shared-factor box. Never replace its expectation by the product of its means without a theorem.

The reference point is the supplied *Arithmetic tensor geometry* manuscript, Theorem 8.3 and Corollary 8.4, pp. 31–32, on absolute Frobenius correlation with a shared label. The reflection argument and the finite dual are elementary. They do not rely on the manuscript or assert that its theorems provide a signed prime estimate.
