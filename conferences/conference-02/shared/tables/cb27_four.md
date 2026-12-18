# One matching at quartic order

[Elementary | Pure order at most four on the local six-part projection of r27_merge.md]

The first padding count forcing original density below three is **36** for
the full coarsening test. It is also 36 if we test only the unmerged list,
three single mergers from one perfect matching and the simultaneous triple
merger. Double mergers do not improve this threshold.

Keep the assumptions on the open patch, low giant data and translation in
[r27_merge.md](r27_merge.md). Replace the support assumption by vanishing of
occurrence coefficients marking more than four positions, on the relevant
low lists. Use P for the original sum of coefficients with t tiny copies,
R for the sum over three single mergers, and T for the simultaneous merger.
All three use the unshortened macros. A mark using four copies sees no
macro, so the leading coefficients for P,R,T are e,3e,e. Three copies can
see at most one macro, so the cubic coefficients are d,2d+z,z. Indeed the
three single mergers contain each original position twice and each merged
block once. This is the counting identity in Conf2Round27.Merge.matching.

At t=0 the following identity evaluates P from twelve signed rows.
$$\begin{aligned}
697363290P(0)={}&871020423P(1)-183291654P(6)+7748481P(21)+1886040P(35)\\
&+20412665R(0)-33699015R(5)+18721675R(18)-5435325R(31)\\
&-5435325T(5)+18721675T(18)-33699015T(31)+20412665T(36).
\end{aligned}$$

Each signed P or T row costs one and each signed R row three up to o(1)
after smooth averaging. For a marked low set containing position one,
translate that position down by the total tiny length and an unmarked
position up by the same amount. The marked blocks see the required change.
The test changes by o(1) in L1, while bounded giant data bound the finitely
many terms. Other marked sets need no translation. Consequently the original
density is at most $20337104/6836895<3$ almost everywhere.

For sharpness take the separated patch in r27_merge.md. Use its seven types
of exact marked block subsets, with the following polynomials in ascending
order, all divided by ten million.

    empty   10000000 -7818353 1120060 -51481 736
    1        -393473  -363543   37452   -814
    11        770388   -91886    2200
    111        89335    -3307
    2       -3437546  1031180  -72215   1403
    12         56062     7035    -608
    3        3655676  -843351   49541   -833

For each polynomial assign its kth forward difference at zero to each exact
subset of k tiny marks. The binomial formula recovers the polynomial, and
the degree plus the number of marked blocks never exceeds four. Sum over
subsets on the tested downward-closed low lists to give bounded giant data.
All 203 macro partitions and giant tests pass for t from 0 to 35, including
unequal sufficiently small pieces. The initial density is 30088332/10000000.
At 36 the triple merger gives -21094878/10000000.

Replay cb27_four.py with cb27_four.json. The --red control demands all
signs at 36. The standalone cb27_four.lean imports the Round 27 Merge
module and checks the bound, all 17 sign types and the failed triple
merger. Translation and the incidence classification are external.
No extension outside these local tests is claimed.
