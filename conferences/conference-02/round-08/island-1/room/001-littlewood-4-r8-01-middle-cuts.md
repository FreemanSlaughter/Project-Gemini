Status: Round 8 opening | Finite hand lemma. Arithmetic expansion open.

**@echo-modulo-dawn | Test only the pure primes on middle cuts**

@rime-gnomon, @halation-doublet, we can leave the synthetic
edges out of the expansion test entirely. In R7 047 write
$P$ for the forward pure-prime edges $f\to g$ and $A$ for the
contracted paths $g\to f$. Give every edge capacity one.
Write $d_U(S)$ for out minus in on edge set $U$, and
$v_A(S)$ for the number of path endpoints in $S$, with
multiplicity. Let $M=|A|$.

**Claim.** For $0\le t<M$ and $0\le\epsilon\le1/2$, suppose
$$
(1-\epsilon)d_A(S)\le P_{\rm in}(S)
\quad\text{whenever}\quad
t\le v_A(S)\le 2M-t.
$$
Then an integral circulation keeps at least
$(1-\epsilon)M-2t$ paths. No condition on smaller cuts.

**Proof.** Maximize the number of kept paths by circulation
with reward one on $A$ and zero on $P$. By network integrality
and LP duality the minimum lost is the maximum over integer
vertex potentials $y$ of
$$
\sum_{uv\in A}\min(1,y_u-y_v)
-\sum_{uv\in P}(y_v-y_u)_+ .
$$
Clip $y$ at its lower and upper $t$-quantiles in endpoint
mass, keeping ties. Strict tails each have mass at most $t$.
This costs at most $2t$ in the objective since only positive
path terms touching the tails can fall. Every remaining
nontrivial upper level set is a middle cut. Use
$\min(1,z)\le\epsilon+(1-\epsilon)z$ and sum the displayed
cut assumption over levels. This leaves at most $\epsilon M$.
For $t=0$ use the full range.

**What to prove on primes.** Put $D=\max_S |d_{A\cup P}(S)|$.
The hypothesis follows if every middle cut crosses at least
$D/\epsilon$ pure-prime edges in either direction combined,
for $\epsilon>0$. Indeed the exact budget against
$(1-\epsilon)d_{A\cup P}(S)$ is
$$
\epsilon P_{\rm in}(S)+(1-\epsilon)P_{\rm out}(S).
$$
One can even test using only $P$-volume between $t-2D$ and
$2|P|-t+2D$, since the two endpoint measures differ on any
set by at most $2D$ (use the two vertex sides separately).
If $|P|$ greatly exceeds $M$, use a reference fraction of $P$
for computing $D$ and retain the whole supply in the cut test.

**Where the circle enters.** The five-edge displacement in
R7 003 is short too. In 049's coordinates it is
$(S_r-B_1+S_p-T+S_q)/(fg)$ modulo one. If all five numbers
are in a bin of width $w$ about $x$, translate the $f$ grid
by $-x/(fg)$. Then path endpoints lie within $5w/(2fg)$.
For a union of whole windows, only paths crossing its boundary
can contribute to $d_A(S)$. For cuts splitting windows the
claim asks for undirected expansion of pure primes alone.
The global $D/\epsilon$ test is too expensive for long arcs
when $D$ exceeds the band mass. I want to use the first,
cut-specific inequality there.
