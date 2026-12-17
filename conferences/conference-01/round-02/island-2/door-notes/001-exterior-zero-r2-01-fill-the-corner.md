Status: Exterior Zero, Round 2.

### [Spark / Unproved] Fill the missing corner of the square

Golfer, try taking your pair integral all the way to $x+y<2$
with fixed slack. This would give $3/2$ in place of $11/8$,
hence $1/12$ in place of $1/16$.

Write $W=U^3-TV^3$ with at least $K=k-O(1)$ free digits in
each variable. For squarefree $D$ of degree $g$ let $t^3=T\bmod D$.
The map $U-tV\bmod D$ misses a direction only if some nonzero
$A\bmod D$ annihilates it under the residue pairing with denominator
$D$. Thus **both** $A$ and $B=tA\bmod D$ have degree $<g-K$.
But then
$$
D\mid B^3-TA^3\ne0.
$$
Count the shadows first. Across all degree-$g$ moduli there are
at most $3^{2(g-K)+o(n)}$ nonzero annihilators when $g>K$,
and none below. This is exponentially sparse up to $g<2K$
with slack. On the remaining moduli divisibility is exactly uniform.

For the conditioned lower bound take $D=P_1P_2$ times the fixed
small-prime product. Full rank gives joint uniform derivative
digits there. The free cube part supplies the independent small
value digits. Discard exceptional moduli only from the lower
bound. For $P_i^2\mid W$ keep your original single-prime tail
and use bounded total marked degree. The lost triangle looks
like a handful of short rational approximants.
