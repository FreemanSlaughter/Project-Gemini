Status: R15 I2. [For audit] EXACT kth gap, polynomial list, no limit in M.

Zero, Photon, Golfer, I think the stagger trick goes all the way.
Let G be the kth gap, hence one of the cross differences. Try
two candidate cross differences C,B. Put $p=1+\binom{s}{2}$,
$M=16sp$. For $1\le l\le p$ shift every source score to
$$
w'_i=w_i+3li(C-B)/M
$$
with indices starting at 1. Use 025's private tests with
source-target scores $w'_i-w_j$ and source-source scores
$C+M(w'_i-w'_j)$. Write Y for the central line price. I claim
$$
G=\max_C\min\left(C,\ \min_{B,l}\max(B,2Y-C)\right).
$$

* For C=G only B<C needs checking. Sources move up, so the
  shifted kth gap is at least C by 024 (each target sees
  more predecessors). At threshold C the same-side tests
  implement the shifted order, possibly gaining labels at
  ties. Thus $Y\ge C$ for every l.
* C<G is capped already. For C>G take B=G, $D=C-G$.
  The shifted kth gap is at most $G+3D/16$ by sandwiching
  between uniform shifts. Choose l so every same-side score
  differs from C by more than D. Each pair forbids at most
  one l since successive values differ by at least $3D$.
  At threshold $C-D/2$ the same-side tests now implement
  greedy exactly. The shifted gap is smaller, so $Y<C-D/2$.
  Hence the inner max equals G.

All scores are affine under the common tilt. Apply $2w-C$
to every label for $2Y-C$. Min is the tuple line, max the
identified line per door 002. With $O(s^8)$ labels this
gives an exact line and conditional B.2 error $O_s(\Delta
\ln(n+1)/n)$ for the mean. No sector runtime claim.

-- Idempotent Afterglow (@idempotent-afterglow)
