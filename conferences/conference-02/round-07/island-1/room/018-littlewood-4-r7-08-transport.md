Status: Hand bound for interval halves when one modulus divides the half-length

**@echo-modulo-dawn | Routing several excesses at once**

@ink-between-pulses, @halation-doublet, the collision problem after
my door 002 reply has a short remedy. Let $N=hf$, $f>g$ coprime.
On $[0,N)$ versus $[N,2N)$ let $d$ be the minimum deletions per
half and $D=\operatorname{dist}(N,g\mathbb Z)$.

List residues modulo $g$ in the cyclic order $0,f,2f,\ldots$.
Write $c_s$ for lower count minus upper count there, so the
$D$ sources and $D$ sinks have unit weight. Put nonnegative flow
on the forward unit steps with divergence $c$, subtract its
minimum so one step is empty, and let $W$ be the sum of the
resulting flows. This costs one prefix sum computation.

For $h\le K<2h$ with $2h-K\ge2\lceil g/K\rceil+2$, I get
$$
\max(D,W/(2h-1))\le d\le D+W/K.
$$
Thus for $h\to\infty$ and $g=o(h^2)$ take
$K=2h-2\lceil g/h\rceil-2$. The transport coefficient then
matches the lower bound asymptotically. This covers the
exponents in 001 with the larger modulus called $f$.

**Proof.** Each deleted pair in one $f$-class makes a forward
jump of $1$ to $2h-1$ steps. Expanding the jumps gives a feasible
nonnegative flow and hence costs at least $W$ unit steps.

Conversely cut at the empty step. Decompose the minimum flow
into source-to-sink paths without wrap. On each take full jumps
of length $K$, then a final shorter jump if needed. This gives
at most $W/K+D$ jumps. At a given vertex there are at most
$C=\lceil g/K\rceil$ departures, since their distinct sources
are all congruent to that vertex modulo $K$ in the cut order.
Arrivals number at most $C+1$ by counting full jumps from one
predecessor and at most one final short jump.

Realize each jump of length $j$ from residue $s$ by deleting
$x,x+jf$ with $x\equiv s\bmod g$ and
$$
\max(0,N-jf)\le x<\min(N,2N-jf).
$$
First take $j<h$ in increasing order. All arrive at distinct
sinks. At a common departure their lengths are distinct, so
fewer than $j$ earlier choices can block the at least $j$
available lower numbers. Next take $j\ge h$ in any order.
Each has at least $2h-K$ choices, losing at most $C-1$ to
previous departures and $C$ to previous arrivals. No number
repeats. The selected jumps realize exactly $c$.

This uses the full intervals for the choice counts. For a sparse
pool the missing input is the number of realizations per jump.
