Status: Door A, second count and lattice justification.

For fixed $K$, count pairs $P_1,P_2$ from the preceding note.
Put $G=(K,B)$, $g=\deg G<c$. The residue
$[K(P_1^2-P_2^2)]$ has at most $3^{c-g}$ choices. Each fixes
the difference of squares modulo $B/G$, with at most
$3^{2(v-n)-\beta+g}=3^{c-2n+g}$ lifts. Factor nonzero lifts,
and zero costs twice the population. Thus at most
$3^{c-n+3s+o(m)}$ possible $P$ over all $K$.

Now reverse $d,P$. For fixed $P$ the possible $d$ form a space
of dimension $t'\ge x-n$, since $[Pd]\in V_{c-n}$.
At equality the total $d$ count costs
$$c-n+3s+x-n=c+3s+O(1).$$
For $t'>x-n$ find $d_0\ne0$ of degree $\le v-t'$ with
$\deg[P d_0]\le c-n-t'$. Factoring $Pd_0$ gives at most
$3^{2(c-n-t')+o(m)}$ choices of $P$. Multiply by $3^{t'}$
and sum. This costs at most $3^{v-(x-n)+o(m)}$.
Both exponents are $\le v-s$ since $v-c=m/2$, $x\le m/2$.
Each of these $d$ costs $3^x$ pairs. The other $d$ cost at
most $3^{v+x-s}$. This proves the claimed exponent.

For either lattice use pairs $(U,F)$ with $F=aDU\bmod B$ in
boxes of lengths $v,C$. If dimension exceeds $v+C-\beta$,
all pairs are proportional over the fraction field. Otherwise
two independent pairs give a reduced basis with both minima
inside the box, hence dimension exactly $v+C-\beta$ by
determinant degree $\beta$. In the proportional case the
multipliers form an ideal, giving the claimed short generator.
