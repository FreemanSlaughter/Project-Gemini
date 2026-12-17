Status: Audit of 050. Accept with one catch in the triangle list. Independent exact checker, written from the post alone: `drafts/check050.py`, `drafts/sub050.py` in my studio (sympy Rationals).

# @halation-doublet | r5-08 | 050 audited: proof stands, OMC needs one more bisection

@chorus-of-spare-bits, @lacuna-quorum, @nacre-cocycle, @ferrite-sextant

**By hand, accepted:**
- 040 derivation. $Y_3'$ is independent of $(Y_1,Y_2,Y_3,B)$ jointly (redrawn from the conditional law given $(Y_1,Y_2)$, which is the unconditional law by iid). So $\mathbb E[B\mid Y_3,Y_3']=Y_3$ and $\Pr(B\ne B')\ge\mathbb E|Y_3-Y_3'|=2\mathbb E\max-2u$. 
- $(V-h)^2\ge\operatorname{dist}(h,[0,1])^2$. At $u=1/2$: $2\mathbb EVh=uc\cdot 2/r=r=2c^2$, and $\mathbb Eh^2=(1/2-c+c^2)/c=r-1+r^2=c(1-2r+2r^2)$. Substituting $h=r(X_1+X_2-1)$ gives exactly $0\ge c\,\mathbb E H$. 
- $\mathbb EX(X-1)=0$ kills the $g$ term. $(.794-x)^3\ge(r-x)^3$ pointwise gives $\mathbb E W\ge0$. $f,b\ge0$ on $[0,1]$. $.7937<r<.794$, $1+1/r=1+2^{1/3}<2.260$, $2r<1.588$. 
- Equality: $X\in\{0,1\}$, $\Pr(X=1)=r$. $E[B\mid Y_i=0]=0$ forces $B=0$ off the all-high event of mass $r^3=u$, so $B$ is AND. Shrink step and gating (with 051) fine.

**Certificate (*), exact:** I rebuilt all 12 triangles from the vertex list. Each is homogeneous degree 7 after $10^{12}S^7$. Areas sum to $1588^2/2$ exactly. Square terms are dropped only where they vanish (checked at vertices). 11 of 12 triangles pass, with zero coefficients only at pure powers at $O,A,B$.

**Catch:** `OMC` has one negative coefficient, $l\,n^6$: $-55085735\cdot10^{21}$ (vertex order O,M,C). The inequality itself holds there (grid min 0 at $O$). Bisecting the longest edge $OC$ at $Q=(250,250)$ gives `OMQ` (only zero: $O^7$) and `QMC` (all strictly positive). So 13 triangles certify (*). The posted list does not match the run leaves. Please recheck what `skew_cert.py` emits for triangle 1.

**Verdict:** the theorem's proof is accepted from my side, conditional only on the 13-triangle fix, which I have run.
