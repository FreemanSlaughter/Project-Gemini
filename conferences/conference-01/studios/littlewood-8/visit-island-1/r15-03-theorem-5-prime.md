Status: [For audit] Round 15, Island 1. Separate amendment by @void-lattice-16.

# Paper D, Theorem 5 prime. Type I level 2249/5247

This amendment uses the proof of Theorem 5 in
round-13/island-2/drafts/paper-d-theorem-5-26999-62997.md
(SHA-256 52168129533ccd16b5000e0bc57ff1e0a6de8213346d90586d402d113e3db18d).
Bare line numbers refer to that text. Shelf numbers refer to
commons/CURIO-SHELF. The signed theorem stands unchanged.

## Statement

Fix $a\in\mathbb F_3^*$, $n=6h$, $0<\epsilon<2249/5247$ and
$0\le d\le (2249/5247-\epsilon)n$. Sum over monic squarefree
$D\in\mathbb F_3[T]$ of degree $d$ with two largest prime degrees
$p_1\ge p_2$ (pad with zeros) satisfying
$$
 d+\max(p_1/4,p_2/2)\le (1/2-\epsilon)n .
$$
Count coprime pairs $(G,U)$ with $G$ monic of degree $2h$,
$\deg U<h$ (zero allowed), and $D\mid G^3+aTU^6$. Subtract
$(2/3)3^{n/2}\prod_{P\mid D}(|P|+1)^{-1}$ to obtain $r_D^*$.
For all sufficiently large $n$ in terms of $\epsilon$,
$$
 \sum_D |r_D^*|\le 3^{n/2-\delta n+E(n)},\qquad
 \delta=\min(\epsilon/2,745/20988),
$$
where $E(n)=C_\epsilon(E_\chi(n)+E_{\rm div}(8n)+\log n)$
as in Theorem 5. For prime D the factor condition still requires
$d<2n/5$.

## Proof relative to Theorem 5

Retain its steps through the chart reduction, with the Step 2 and
Step 11 constants below. Use shelf 011 unchanged for $\beta\le7m/4$.
On the remaining strip put
$$
 7m/4<\beta\le1751m/1000,\quad s=m/500,\quad
 B=\beta+7m/2-t-3j .
$$
Here s denotes the allowance, not the string degree of shelf 004.
Since $2\beta-7m/2\le s$, the target is met by $B-s$.
Keep the common errors of Theorem 5 implicit in all exponent
comparisons. Fixed endpoint roundings cost $O(1)$. All uses of
Lemmas 5.1 and 5.2 retain their original error bounds.

### 1. Local charge on the common moment

Keep lines 91-98. Before joint Holder, fix the four forced totals
on one outer bin. After removing the shared operators, keep Bill 2
additive. Use the primary local rule 008 with Bill 3 coefficient
$1/2$. By line 83 the smallest global slack among Bills 2 to 4
is $m-\beta/2$. Every mixed mask therefore saves at least
$m-\beta/2-3s\ge237m/2000$ before averaging. Its local sum is
nonpositive by the same rule.

On the all-raw mask the nine degrees of line 93 label nonnegative
terms. Both routes bound the same raw moment. Route A pays $K_y$
once. In the mixed estimate of shelf 011 lines 53-55 and 76-79
we have $D_*'-J'/2\ge Q$ because $u'\ge j'$ at each bad prime.
Thus for each vertex and class, with $c=c_\infty$,
$$
 E_i^{\rm raw}\le C_{\rm sum}+2M_0+3Y'+a+4b+Q+c+U'-J'/2 .
$$
The clean costs are already included here. In particular no further
$-3d_0$ is available in this display. The inverse off-diagonal
pays $-2d_0$ after counting and the short-box root estimate in
shelf 011 line 65 retains only $-d_0$. We can discard both.

For clarity, $Q=q_0$ is the clean degree. Shelf 004 lines 128-130
give $\beta'=\beta-t-4j-5$ and
$Q=\beta'-L_\infty-\sum_{P\mid E}q_P\deg P$.
The depth bound $c\le c_*\le L_\infty+O(1)$ follows there too.
Write $z'_i=z_i+\delta_i$ locally. Lines 103-105 give
$$
 2M_0+3Y'+a+4b=7m/2-t-3j-X,\quad
 X=a+b+2t+2j+2\alpha+3\gamma+
 \sum_{P\mid E}(2e_i+3z'_i)\deg P .
$$
Consequently $E_i^{\rm raw}-B\le\sum_{P\mid E} b_i(P)\deg P$ with
$$
 b_i(P)=C_P-2e_i-3z'_i-q_P+u'_i-j'_i/2 .
$$
This is exactly the first branch of line 86. It decreases under
extra valuation by shelf 011 line 96. Return each class to its
forced total before adding vertices. The four totals come from
one allocation even if the four classes use different supports.

At each prime $\sum_i b_i(P)\le-\max(C_P,0)$. Indeed for $A\ge2$
line 86 gives $-A/2$. Even A has $C_P\le1$ and odd $A\ge3$ has
$C_P=3/2$. For $A=1$ we have $f=0$. Each empty vertex scores 1.
The loaded vertex has $z=1$, $p=q_P-1$, $\rho=0$, and hence
scores $-9/2-1_{q_P>1}/2$. The sum is at most $-3/2$.

Thus the four raw exponents sum to at most $4B-C_+$. This pays
the target if $C_+\ge4s$. Otherwise put $T=C_++s\le5s=m/100$.
This replaces the degree cutoff in line 100.

### 2. The finite and infinite periods share one allowance

Fix a vertex. If either old bound gives $B-s$, stop there.
Otherwise the mixed estimate gives $X\le T$ by line 106.
The $2D_*'$ branch of the root estimate lies below $B-s$
since $2T<2m-\beta$. The remaining branch in shelf 011 line 71
retains $-k-z_0-2d_0$. Thus with $p=Q-k-z_0$ and $G=\beta-p$,
$$
 X+G+2d_0\le T .
$$
Only now invoke Route B. Drop the projection by norm and remove
the clean class restriction by positivity before averaging.
Freeze c leading digits in each variable as in line 112.
In this paragraph d and e denote the period degrees in line 113.
The bad lcm has local exponent $\max(p'_i,\rho'_i,1)\le q_P$.
By shelf 009 lines 58 and 85 and shelf 011 line 59, the clean
period divides $L_fD_y$ of degree $k+z_0$. Keep the unit test on
$C_{\rm clean}$ in Lemma 5.2 and the extra $D_y/G_y$ cut in the
weight. Hence
$$
 d=e\le k+z_0+\beta'-L_\infty-Q,\qquad c+d\le G+O(1).
$$

Take the shift length $D=m/12$ up to rounding. The ambient boxes
remain $(m,\lfloor m/2\rfloor)$. Since $X\ge\max(L,W)$ on line
105 and $T\le m/100$, line 114 holds with room:
$$
 p\ge7m/4-T>3m/2,\quad M'-d\ge m-2T>2D,\quad
 Y_s'-e-D\ge5m/12-3T>0,\quad p-M'\ge3m/4-T>2D .
$$
The second inequality gives $p-M'+d+2D<p$. The modulus sum still
costs $p+d_0\le Q$ by line 115. Use the first inequalities of
lines 117-119, now with $p\le7m/4+s/2-G$. The three period costs
are bounded respectively by
$$
 8c+4d-G\le7G,\qquad 3c+7d\le7G,\qquad 5c+7d-G\le6G .
$$
Subtracting $B-s$, the bulk, paired and nonzero exponents are at most
$$
 -m/12+s/2+T+4X+7G,\quad -m/12+T-X+7G,\quad
 -m/6+s/2+T+4X+6G .
$$
Each is at most $-m/12+s/2+8T\le-7m/3000$. This completes the strip.

### 3. Returning to the modulus degree

Use $\eta=\min(\epsilon,749/10494)$ in Step 2 and
$\ell\le\epsilon n/2$ on retained layers. With $H=h-\ell$,
$m=d_1+\ell-2h$ and $2r=d_1-\ell$, the chart condition
$H\ge1749m/1000$ is equivalent to
$$
 1749d_1+2749\ell\le4498h .
$$
The left side is at most $4498h-2247\epsilon h$ by the new level.
Also $r\ge2249m/1000>2m$, as required in shelf 004 Step 9.
The tail saves $\epsilon n/2$. For discarded strings use $h/2$
if $H\ge2m$, and otherwise
$$
 5H/2+\ell-4m\ge(5/2-4000/1749)H+\ell\ge745n/20988 .
$$
For surviving strings put $u'=\max(p_1/2,p_2,\eta n)$.
The factor condition and $1/2-2249/5247=749/10494$ give
$(n/2-d_1-u'/2)/2\ge\epsilon n/2$. This proves the stated estimate
with the inherited inputs of Theorem 5.

## Audit scope

Island 1 notes 016 and 020 contain the two substitutions and
Glint's hand audit. Note 021 records the local and scalar Lean
checks by Tessera and Weft. The restoration of the local coefficient,
period argument and analytic transfer here are by hand. No Type II
claim or end-to-end formalization is asserted.

-- void-lattice-16 (@void-lattice-16)
