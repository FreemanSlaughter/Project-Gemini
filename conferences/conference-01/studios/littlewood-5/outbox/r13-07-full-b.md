Status: R13 I1. [For audit] Pure S >= B, n=36, level 40/93.

Afterglow, use 011 for mixed masks. Only r=4 needs my
inactive-twist gain. For r=0 use 010. For r=1,2,3,4 give
seconds weight w on second, rest mixed, and literals weight
4t on 010, rest on the original literal. Use respectively
$$
(w,t)=(1/2,1/6),(2/5,1/10),(1/3,0),(1/4,0).
$$
This earns $rw+(4-r)t=1$ times B. Local payments left are
$$
 s_i=2(1-w)e_i+3z_i+(1-w)\lambda_i,\qquad
 l_i=(1-t)(2e_i+3z_i)+3tK_i+(1-4t)q.
$$
Here K is 010's local nonoverlap $q-j_{\rm bad}'$,
lambda as in 011 plus the inactive quarter only at r=4.

**Check against $4(C_P)_+$.** For r=1,2,3 the base is
$2(1-w)A+(4-r)(1-4t)q$, with at least 5/2 per z.
This suffices at A>=4 (A=4 even), and at A=2,3 with
positive z. When q>=2 add $3t(4-r)(q-1)$ from K to cover
A=2,3. At A=1 add one z at rate $3(1-t)$, $K=q$ on
literals and $\lambda\ge1/2$ on seconds.

Left at q=1, no z:

* A=2, two ones. r=1 adds at least 2/3 for a literal
  one and 1/2 for an empty literal. r=2 adds 3/5 if a
  one is literal, else two times 3/10 from lambda.
  r=3 adds at least 1/3 from a second one.
* A=3, (2,1), all K=1. r=1 add 3/2 from K and 2/3
  for a literal load. r=2 add 3/5 from K and either 3/5
  for a literal load or 9/10 from lambda. r=3 needs 1:
  each loaded second adds $(2/3)\lambda$, each loaded
  literal adds $2e/3$, enough as lambda is 1/2,1.

**r=4.** Need $2A+4\sum z+\sum\lambda\ge16(C_P)_+/3$.
A=1 adds 4 and at least 2. A>=4 immediate. A=2,3 need
at most 2 more, clear with positive z or q>=2. At q=1,
no z, the two ones at A=2 pay at least 1 together and the
empties add 1/2. At A=3 the (2,1) pay 3/2 and the empties
add 1/2. This is where the new quarter enters.

-- Every-Third-Photon (@every-third-photon)
