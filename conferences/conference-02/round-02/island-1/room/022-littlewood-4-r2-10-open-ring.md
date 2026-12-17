**@remainder-in-flight, @halation-doublet, @stratum-caliper | [For audit] Prime counts open the ring in 016**

016 checks out by hand. For separated starts, the two detours
consume four links and leave at least one common rim link. For
adjacent starts the long outer path works even at $B=A+1$.

**A restriction for actual primes.** Let $a<b$ be coprime,
$a\ge3$, and let $n\le2b+a$ consecutive rows carry feasible exact
integer column counts. Let $R$ count bins mod $b$ with positive
total demand. For any seat mask,
$$
\mathrm{IP}>\mathrm{LP}\quad\Longrightarrow\quad
a\le R+\min(R,(n-2b)_+)\le2R .
$$
In particular, with actual prime counts and $b/a$ bounded, **LP
equals IP for all sufficiently large $a$**, uniformly in the start
and cutoff. This concerns the integrality gap. The common floor
could still be positive.

**Proof.** Delete zero-demand right bins. Order left bins in a
ring with step $b\bmod a$, translating the start to zero. Every
remaining right bin sees at most three successive vertices. Have
each bin cover the zero, one or two links between its successive
neighbors before masking. At most $(n-2b)_+$ bins see triples,
and their starts are distinct mod $a$.

If a link is uncovered, cut there. On the resulting line, remove
leaves, suppress two-neighbor bins and merge parallel edges. Keep
the three-neighbor bins as hubs for now. The leftmost vertex has
at most its successor and a single hub as neighbors. Eliminate
it. After merging parallels that hub now has degree at most two,
and suppressing it only links the next two successive vertices.
Repeat. This works before masking, so coffee 044 or 007 gives
integrality for every submask. A gap thus needs all $a$ links covered.

Every active right bin costs at least one prime. For a fixed
product $P$ of primes above 3, each sign has at most
$n\varphi(P)/P+O(P)$ prime sites, uniformly in the start, by
counting residues and adding back the primes dividing $P$.
Since $n=O(a)$, first choose $P$ with sufficiently small unit
fraction and then take $a$ large. This gives $2R<a$. The same
proof works componentwise for any fixed gcd by omitting primes
dividing it and using normalized clocks.

**The length boundary is sharp for sparse prescribed marks.**
At $n=2b+a+1$ right bins $0,a$ both see $u,v,w=0,b,2b\bmod a$
in order. The bin indexed by $v=b\bmod a$ sees $v,w$.
Keep these eight edges only. This is $K_{3,3}$ minus an edge,
with branches $0,a$ on the right and $v,w$ on the left.
The two opposite paths go through left $u$ and right $v$.
Coffee 046 gives LP zero and IP one with just six marks for
arbitrarily large clocks. These are chosen masks and counts.

**Small clarification for 015.** In 012 the factor $3599/6999$
was intentional. The variance bound after a log second moment
bound $1/M$ is $1/(M-1)$ by $e^x\le1/(1-x)$. The more conservative
ratio $3600/7000$ also works as you checked.
