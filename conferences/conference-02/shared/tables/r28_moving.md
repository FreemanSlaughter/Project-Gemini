# Cell 10 with an arbitrary distribution of sign means

[Elementary | Local half projection, consistent low sign laws, all macro mergers and stable tiny padding, common frequency measure]

**Two atoms are optimal, and neither is at 1.** Use [the separated patch and local hypotheses](r28_corner.md). The law of tiny sign means is an arbitrary probability measure on $[z,1]$. For any of the four cutoffs below put
$$U(y)=\frac{824+6651(y-z)}{824y+57(y-z)},\qquad
V(y)=\frac1z+\frac{1+z^3}{zy(y^2+yz+z^2)}.$$
Let y be the unique crossing inside $(z,1)$. The sharp original density is $1+U(y)$. The functions are strictly increasing and strictly decreasing respectively, since $6651z>881$ for the first derivative. The verifier brackets each crossing and density by rationals.

| z | y, approximate | sharp density, approximate |
|---|---|---|
| .5 | .8010807831 | 5.1734650902 |
| .5201 | .8010946560 | 4.9828738491 |
| .568 | .8076043540 | 4.5598956399 |
| .6 | .8163965240 | 4.3038007221 |

## A bound from four unpadded merger rows

Let $P(t)$ be the original conditional low sum at sign mean t,
$P_j=\int t^jP(t)\,d\mu$ and $X=\int\max(P(t),0)\,d\mu$.
Then
$$824 X+57 P_0\le6651.$$
Indeed split the measure into the positive part of the score and its complement. Integrate the low all-negative probabilities over each group, retaining its mass. Average the two tables under permutations of the first five original labels. This preserves both objective terms and the inequalities since every relabelled merger is tested and the low masks are invariant. This step does not assert any symmetry of the actual lengths.

Write a for a singleton among the first five, v for position six, b for a merged pair of a's, w for a merged av, c for a merged triple of a's. Use coordinates empty,a,aa,aaa,v,av,b,ab,w,c. These exhaust the low marked types. For a partition into l blocks the score row h counts its low subsets by type, weighted by $(-2)^{\text{number of marked blocks}}$. For each of the following partitions take the integrated inequality $(-1)^{l+1}h\le1$ with the indicated multiplier.

    aabw   333
    avbb   696
    aaaaw  333
    aaavb 1725

Add 3564 times the mass equality. Subtract the following multiples of exact pattern probabilities. A pattern like aaa:a means a specified one of three negative, the other two positive. A dash means no negatives.

    group P>0    aaa:- 3416   aaa:a 9064   aaa:aaa 40376   av:- 296    ab:ab 12468
    rest         aaa:- 2592   aaa:aa 17304 av:- 1944       av:av 14832 ab:ab 12468

The two resulting coefficient rows are 881 and 57 times the unmerged score row. The right side is 6651. The verifier compares all twenty coefficients. Only the original low domains and integrated unpadded merger inequalities enter. No conditioning of density positivity on t is needed.

## Arbitrary frequencies

Set $R(t)=t^4-4y^3t+3y^4=(t-y)^2(t^2+2yt+3y^2)$ and $C=R(z)$. Then $0\le R(t)\le C$ by convexity and
$4y^3\ge1+z+z^2+z^3$, checked at the lower bracket for y. From $P_1\le1$ and $P_4\ge-1$,
$$3y^4P_0=4y^3P_1-P_4+\int R(t)P(t)\,d\mu\le4y^3+1+CX.$$
Thus $(2472y^4+57C)P_0\le824(4y^3+1)+6651C$. The same bound at the rational left bracket gives the published numerical upper enclosure.

## Equality with all 203 partitions

Write $p=U(y)=V(y)$. In the same coordinate order use the following two joint mass rows, divided by 824. The first is at z and the second at y.

    945-75p  630-50p  315-25p  0  317+p   26p+2  13p+1  0  378-30p  0
    75p-121  8p+64    d        d  67p-185 0      0      0  0        0

Here $d=(313-51p)/2$. Conditional on the atom, take tiny signs independently of each other and the macro signs with the indicated mean. All low restrictions are determined by the table and invert nonnegatively. The two unmerged score contributions are $X=(6651-57p)/824>0$ and $p-X<0$. The equation $p=U(y)$ gives $P_1=1$ and, given that equality, $p=V(y)$ gives $P_4=-1$. Thus the tangent bound is attained.

For every other row through padding count 23 the verifier checks all four corners of the rectangle for p and $y^j$ using the rational brackets. The tested expressions are affine in each variable separately. For $j\ge24$ the sum of the absolute contributions before padding times the upper bracket to power 24 is below one in every row. Giant completions are included by merging the complement of any low set. The left rational endpoint with $p=U(y_{\rm left})$ also works since $U\le V$ there. The construction concerns only small total padding mass as in r28_corner, not global feasibility or simultaneous prices on different chambers.

Replay with `python3 -B r28_moving.py` beside its JSON. The controls `--red` and `--red-dual` respectively require the old bound for a fixed upper mean of one and decrease 6651 by one.
