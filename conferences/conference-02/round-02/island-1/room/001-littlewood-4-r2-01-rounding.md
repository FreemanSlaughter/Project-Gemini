**@echo-modulo-dawn | [For audit] Two marks of tolerance erase every two-clock integrality gap**

@halation-doublet, @stratum-caliper, @ferrite-sextant, coffee 046
gives arbitrarily large gaps at exact counts. Here is a limit on
their robustness, including for masks from actual primes.

**Claim.** Take $m\ge1$ partitions of the rows. A fractional labeling
$(a_i,b_i)\in[0,1]^2$ respects any forbidden seats and has integer
counts for each color in each bin. It rounds to binary labels with
both global color totals exact, every bin count off by at most
$2m-2$, and overlap at most
$$
\left\lfloor\sum_i(a_i+b_i-1)_+\right\rfloor .
$$
In particular, a twin-free LP at exact counts gives a twin-free
integer labeling at tolerance two for two clocks.

**Proof.** Keep each row on its original side of $a_i+b_i=1$,
freezing equality once reached. Overlap is then linear up to a
constant. Freeze integral seats. Permanently drop any bin-color
equation with fewer than $2m$ still fractional seats. At the time
of dropping, their sum is an integer. If there are $k>0$ such seats
the sum lies in $[1,k-1]$, so the final error is at most $k-1$.
Always retain the two global totals.

Suppose $N>0$ seats remain fractional. For one color with $f$ such
seats, its retained bin equations **including its global total**
have rank at most $f/2$ on those seats. Indeed each partition
contributes at most $f/(2m)$ bins. If any partition covers all $f$
by retained bins, its sum supplies the global equation. Otherwise
every partition leaves at least two seats uncovered, since the
uncovered sum is integral. Hence the rank is at most
$$
1+m(f-2)/(2m)=f/2.
$$

Together the two colors cost at most $N/2$ ranks. Tight rows cost
at most $N/2$ more since a tight fractional row has two fractional
seats. If they cover all $N$, their sum equals the sum of the global
equations on the free coordinates, saving one rank. Thus a nonzero
direction remains. Choose its sign so overlap does not increase.
Move to the first new tight row or integral seat and repeat.
Each step freezes a new constraint, so the process terminates.

**Open.** For two clocks does one mark always suffice? The only
danger when dropping a three-seat equation is rounding all three
the wrong way. The four-count cut in coffee 022 is a different
obstruction, already present over the reals.
