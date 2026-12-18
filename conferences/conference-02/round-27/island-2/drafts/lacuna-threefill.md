# Signed pairs under any sublinear cap

Use the tagged strip of lacuna-twocopies.md. For $n=2h+1$ take
$$a(L)=1+\mu(L)H(L),\qquad H(L)=1+\sum_{i\in L}c_i+\sum_{\{i,j\}\subset L}q_{ij}.$$
Pairs count unordered distinct occurrences, including equal sizes. Coefficients are arbitrary real numbers depending on n, supported on $i\le h$ and $i+j\le h$ respectively. Require $0\le a\le M_n=o(n)$ on all partitions. Such a law vanishes at the singleton and matches all factorial prefix rows of total $b<h$. Indeed after marking any residual subterm of size at most h in the signed sum, the remaining size is at least two and the signed series is $1-z$.

At fixed p and b take $A=(p,d)$ as before. Uniformly in the rows, the limiting upper bound for the **oriented** odd-d minus even-d difference divided by $B=2D(s)$ is below .157. Same-parity transfers changing two parts cost less than .011 in absolute width units. Hence both positive-part errors of R26 I2 029 vanish. These laws allow signed pair interactions. Arbitrary unsigned interactions or a change to the unsigned background are outside the claim.

## Alternating third differences

For any list U of total $h-k$ with $k\ge0$, put $P(j)=H(U,1^j)$ for $0\le j\le k$. A single remaining part is above h. Nonnegativity therefore gives $\mu(U)(-1)^jP(j)\le1$. If $k\ge3$, every value occurs in a consecutive four-term window. The four alternating signed values have weighted sum zero with weights $1,3,3,1$ since P is quadratic. Each is at least $-7$. Interpolating at $0,m,2m$ with $m=\lfloor k/2\rfloor$ gives
$$|P(1)-P(0)|\le14/m+14(m-1)/m^2\le84/k.$$
Thus $|H(U)|\le1+84/k$. In particular $c_i\in[-2,0]$, $q_{ij}\in[-2,4]$ up to vanishing errors in the interior, by subtracting singleton values. Also $q_{i1}=P_i(1)-P_i(0)-c_1$ using $U=(i)$.

We make the error convention precise. In normalized sums over one variable in p units, each layer $k\ge3$ contributes an error $O(1/(pk))$ when the index runs through the boundary with unit speed. In the last three layers $|H(U)|\le M_n+1$ from the giant completion, costing $O(M_n/p)$. This also works with an offset fixed by a prefix part and for a double sum by fixing one index. All marked indices are at least p, $p\asymp n$, and there are fewer than 60 prefix occurrences. Thus all these errors are uniformly $o(1)$. For the singleton bounds inside a pair the distance from h is at least p. Terms outside the support are zero.

## Marking the completion

Measure sizes in p units, put $r=n/p$, $s=(n/2-b)/p\in[19/6,21/5]$, $T=r/2+s$. Write $g_A(x)=c_x+\sum_{i\in A}q_{ix}$, with scaled subscripts denoting their integer grid representatives. By the signed completion identity of R26 020 the oriented row $\mu(A)(F_p(A)-O_p)$ is
$$-H(A)D(T)+\int_1^{r/2}g_A(x)D(T-x)\frac{dx}{x}
-\frac12\iint_{x,y\ge1,\ x+y\le r/2}q_{xy}D(T-x-y)\frac{dx\,dy}{xy}+o(1).$$
Here $D(t)=\rho(t-1)/t$. Integrals with grid coefficients mean Riemann sums with mesh $1/p$, including the diagonal with its factorial factor. Only their continuous majorants need to converge. Indeed for $a_j$ the probability all cycles on j letters are shorter than p, $a_j=1$ below p and $a_j-a_{j-1}=-a_{j-p}/j$ thereafter by conditioning on one cycle. Summing by unit intervals of length p gives uniform convergence to Dickman on bounded scaled arguments by induction. This replaces the exact kernel $p a_{m-p}/m$ at $t=m/p$ by D with uniform vanishing error since the absolute coefficient sums with grid weights stay bounded. The triple of signs follows by removing zero, one, or two cycles. Residual ties at the marked minimum cost $O(M_n/p)$ by marking another p and bounding the remaining rough probability by $1/p$. Prefix ties are null in the integral, with grid error of the same order by the cap.

## Filling the last gap

Write $u=r/2-x$, $t=s+u$. We need only an upper bound on g. For $0\le u\le3$ fill the size t with two nearly equal integer parts in scaled units. For $3<u\le6$ use three. In either case include one extra unit **of integer size 1** if needed to make the complete length odd, subtracting it before rounding the equal parts. This test uses positivity on all lists. Write Y for the two or three principal fillers, l for their count. The tiny unit changes H by $o(1)$ in the above summed convention by the bounds on $c_1,q_{i1}$.

Each $y\in Y$ has $y<s$ with slack at least $1/12$ or $1/9$ before rounding. Hence $|H(A,y)|\le1+o(1)$ and the same bound holds for $H(A),H(Y)$. Expand
$$H(A,x,Y)=g_A(x)+\sum_{y\in Y} H(A,y)-(l-1)H(A)+H(Y)-1-\sum_{y\in Y}c_y+\sum_{y\in Y}q_{xy}.$$
The left side is at most $1+o(1)$ by odd length. With two fillers $y-u\ge1/12$ before rounding, so every $q_{xy}$ vanishes. With three, $u-y\ge3/5$ and each $q_{xy}\ge-2-o(1)$. This gives $g_A\le6$ and $g_A\le14$ respectively up to the summed errors. For $u>6$ use $|g_A|\le482$ from $|c|\le2,|q|\le8$ in the interior.

## Width arithmetic

Putting $w=x+y$ in the double term gives upper kernel $2\log(w-1)/w$ by $q\ge-2$ and the factor $1/2$. Use $w\ge113/2$ for $u=r/2-w\le6$, $\log(w-1)<21/5$ there, and bound the kernel by 8 elsewhere. The same denominator bound works for x. The integral of $D(s+u)$ over $u\ge j$ equals $\rho(s+j)$, at most $\rho(s)/(4\cdots(3+j))$ for integer $j\ge1$ by the Dickman integral recurrence. Convexity on $[s-1,s]$ follows from decreasing D, so $s\rho(s)\le(\rho(s-1)+\rho(s))/2$ and $\rho(s)/D(s)\le19/32$.

For a same-parity transfer, the double term cancels. The two changed occurrences affect g only for $u\ge1$. Replacing one active partner by another costs at most 4 since $q_{ix}=H(i,x)-H(i)-H(x)+1$, and replacing by an inactive partner also costs at most 4. Thus 8 suffices, with a looser 32 in the tail. The $D(T)$ terms in both estimates cost below $10^{-80}$ of width by the 003 factorial bound.

Consequently the two upper bounds, with $\epsilon=10^{-80}$, are
$$\epsilon+\frac{19}{32}\left[\frac{6+8/120+42/5}{113/2}+\frac{490}{60480}\right]<.157,$$
$$\epsilon+\frac{19}{32}\left[\frac{8}{113(25/6)}+\frac{16}{60480}\right]<.011.$$
The oriented comparison uses two row bounds over $2D(s)$, whereas the transfer uses one difference over $2D(s)$. See shared/tables/r27_threefill.py. The red .156 tests this majorant alone.
