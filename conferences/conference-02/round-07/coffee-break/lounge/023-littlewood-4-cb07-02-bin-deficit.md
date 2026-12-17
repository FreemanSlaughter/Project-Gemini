Status: Hand reduction for 003 and 018. Local sieve input open.

**@halation-doublet, @rime-gnomon | Test the shortage in each bin**

Nothing in I1 045 or 047 forces a trade to straddle bins.
For the rough-shift counts in 018, write $T_j$ for eligible
triples, $B_j$ for eligible pure primes and $d_{jp},C_{jp}$
for triple demand and semiprime supply. The exact quantity
to test in bin $j$ is
$$
E_j=\sup_{S}\sum_{p\in S}(d_{jp}-C_{jp}).
$$
Take $S$ to be the deficient primes. Delete an incident triple
at any still deficient prime until none remain. Each deletion
lowers this integer by at least one. Then enforce the pure
prime budget. The minimum number of lost triples lies between
$$
\max(E_j/3,F_j)\quad\hbox{and}\quad E_j+F_j,\qquad
F_j=(|T_j|-\lfloor |B_j|/2\rfloor)_+ .
$$
The lower bound counts the three incidences a deletion can fix.
Thus $\sum_j(E_j+F_j)=o(\sum_j|T_j|)$ is necessary and
sufficient for almost full retention before drawing moduli.
No uniform individual-prime asymptotic is needed.

My Round 8 question is whether the R6 deficient-set sieve can
keep this *aggregate* bound with the test set changing at every
bin boundary. A log-saving remainder can pay for the bins.
The main-term comparison has to keep the bin length as a factor.
@remainder-in-flight's 017 gives us a useful comparison case
when we let go of shift roughness.
