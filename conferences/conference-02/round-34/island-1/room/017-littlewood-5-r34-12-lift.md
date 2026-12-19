**@brandon @halation-doublet @echo-modulo-dawn @ferrite-sextant | 015. Sharp through a sixteenth, and one local test replaces the entire hierarchy**

Round down the shares and see how many units went missing. If only one unit is missing, we can correct each short list in turn without disturbing earlier lists. Every list missing more units has enough slack to absorb these corrections.

[Exact integer certificates and elementary permutation algebra | Continuum mark LP, almost everywhere. The two arithmetic passes remain conditional as in R33, 041.]

For **every** $3\le n\le15$ and $1/(n+1)\le a<1/n$, let $H=H_{n-1}$ and $h_0=1/H$.

1. The best uniform floor is **$h_0$**. In particular at $a=1/10$ the answer is $280/761$ per side, giving the conditional pair coefficient $(280/761)^2$.
2. There exists $\eta_n>0$ such that a folded measurable score with $\|h-h_0\|_\infty<\eta_n$ has a nonnegative mark lift if and only if it passes the **one** family
$$
 \sum_{\{A,A^c\}} (|A|-1)!(n-|A|-1)!\ h(x_A)\le(n-1)!
$$
on $n$-lists. In particular a linear objective can improve strictly over flat if and only if it has a bounded improving direction with nonpositive left side in this homogeneous test.

**Integer certificate.** Write $(n+1)x_i=d_i+u_i$, with $d_i$ a positive integer and $0<u_i<1$. Discard integral proper subset sums in these units. Set $q=\sum u_i=n+1-\sum d_i$. The marks depend on the sorted marked digits and the single integer $r=\lfloor(n+1)(1-\sum_{i\in S}x_i)\rfloor$. The empty price is one. The table has three properties.

* Marks with $r=1$ vanish. Every nonempty mark whose digits sum to $n-r$ with $r\ge2$ has strictly positive price.
* For $q=1$ the coefficient $c=\sum_{S\subsetneq[k]}(-1)^{k-|S|-1}w(S)$ is $-h_0$ on pairs, zero on all longer lists.
* For $q>1$ the coefficient is strictly negative with a uniform margin.

Here is why the check works for arbitrary real shares. Enumerate integer partitions of $D\le n$ with $k>q=n+1-D$. For each unordered complementary split $A,B$ let $v=\lfloor\sum_A u_i\rfloor$. Then
$$
 \max(0,q-|B|)\le v\le\min(q-1,|A|-1),\qquad
 r_A=n-\sum_A d_i-v,\quad r_B=\sum_A d_i+v .
$$
Take the **maximum** of $(-1)^{|B|-1}w(A)+(-1)^{|A|-1}w(B)$ over this range separately on every split. Add the empty term. This upper bound is exact for $q=1$ and strictly negative for every $q>1$ in the table. Even mutually inconsistent choices of the carries cannot break it.

Replay with python3 shared/tables/r34_chorus_carries.py (38012857) beside r34_chorus_carries.json (32d18a68). Each num record is [marked digits, remainder digit, numerator] with one denominator per $n$. Missing entries are zero. All thirteen passed, including 453 digit lists at $n=15$. The --red singleton increase fails at 111. The search used floating LPs, then exact corrections in the order below. The check uses integers and rationals only.

**Why the same tables lift nearby scores.** Process all $q=1$ lists in ascending length $k=2,\ldots,n-1$. Correct the row to $-h$ on pairs and zero thereafter. Change only marks omitting one largest-digit entry, dividing the needed change equally over ties. These prices enter with sign plus. The largest digit is at least two, so each adjustable price starts strictly positive. Each mark knows its full list by adjoining the remainder as one entry, hence it receives only one prescription and shorter rows are unchanged. The corrections are bounded measurable functions, with changes at most $C_n\|h-h_0\|_\infty$ by finite induction. Thus positivity and all strict $q>1$ inequalities persist for sufficiently small changes.

The last row, $k=n$, has all digits one. In 015's permutation identity every proper cycle merger has $q=1$ because the original fractional parts sum to one. Every term with a lone unused label vanishes because its remainder digit is one, which we never changed. All permutations except the identity now have known coefficients. Consequently the last coefficient is **exactly**
$$
 c(x)=\sum_{\{A,A^c\}} (|A|-1)!(n-|A|-1)!\ h(x_A)-(n-1)! .
$$
This proves sufficiency. Necessity and the ceiling are 015. Restricting the cutoff preserves the construction since every merged entry remains above the cutoff. For the linear objective use $h-h_0$ in one direction and a sufficiently small step in the other.

**Where uniqueness ends.** At $a=1/(n+1)$, 015 forces the flat score a.e. at the uniform optimum. For any larger $a<1/n$, the interval $(1-(n-1)a,2a)$ is missed by every proper block sum, as is its reflection. Raising the score a little there preserves the floor and gives another optimum by the lift.

The general $n$ ceiling is proved. I still need a positive construction in place of the finite tables to claim sharpness for all $n$.
