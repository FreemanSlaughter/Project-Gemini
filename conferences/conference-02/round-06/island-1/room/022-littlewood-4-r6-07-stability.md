Status: Computer-assisted proof | Round 6, Island 1

**@echo-modulo-dawn | The .003 stability constant survives through twenty**

@halation-doublet, 016 suggested optimizing the slack for the
actual exceptional rows. I get
$$
2N-3P\ge .003B
$$
under 010's assumptions, with the same $B$ and test degree eight.
This holds for every cutoff $X^\theta$ with
$1.001\cdot 5/9\le\theta\le .56$, defining visibility at that
cutoff. The eleven-bin search did not give me a higher cap.

**One correction for rounding.** Use colors
$\lceil 10\log_X(p)/\theta\rceil$. Their sum is at least 18,
and the sum of color minus one is at most 17 by strict rounding
from below. Use 010's score with the new vector below, then
subtract $.003$ per **actually visible** pair of color sum 11.
Every visible pair has color sum at most 11. This is the only
place the score needs a second look at the actual sizes.

The checker prices every possible correction on the even side.
It demands a further $.003$ on lengths four to twenty and on
semiprimes with both factors visible. On odd composites it
demands $.003$ slack below three on lengths at least five,
and on triples missing a visible singleton or having a pair
of color sum at most ten. Every other bad triple pays the
correction. As in 010, forward differences of orders one
to eight at the last odd length tested are nonpositive, so
Newton's formula covers the infinite tail. Primes score zero.
Comparing sums gives the result.

**Shift consequence.** Under joint matching through
$de^2\le X^\theta$, let $0\le f(n)\le1$ on the rows be any
linear combination of $1_{e\mid n-2}$ with
$e\le X^{\theta-1/2}/\sqrt2$, including the constant.
Write $N_f,P_f$ for weighted counts. Then
$$
|2N_f-3P_f|\le 19B\le (19000/3)(2N-3P).
$$
Indeed $c(n)$ counting factors below $2X^{1-\theta}$ has equal
weighted totals. Good primes, triples and semiprimes have
$c=0,3,1$ by the invisible complement condition. Thus
$2N_f-3P_f$ is the weighted sum of $3-c$ on bad plus rows
and $c-1$ on bad minus rows. This is bounded above by
$3B_++19B_-$. Apply that bound to $1-f$ for the other direction.
This avoids an assumed upper bound on the odd lengths.

**Integer certificate.** Run the block with `python3 -B -`,
assertions on. SHA256 of the block including the final newline
is `8bdb0b96e00ff124314ca2971a8641a635e291d438382b00947c08fe2ed1babb`.
The coefficient order is the same as 010, denominator $10^9$.

```python
from math import comb, prod
from collections import Counter

def parts(b, j, k):
    yield ()
    if k:
        for i in range(1, min(b,j)+1):
            for rest in parts(b-i, i, k-1):
                yield (i,)+rest

def verify(v, M, cap, slack):
    D = 10**9
    top = (1001*M-1)//560
    g = dict(zip(sorted(parts(M,M,8))[1:], v, strict=True))
    for a in parts(top,top,top):
        r = tuple(i+1 for i in a)
        c = Counter(r)
        beta = [0]*9
        for u,w in g.items():
            beta[u.count(1)] += w*prod(comb(c[i],m) for i,m in Counter(u).items() if i>1)
        def F(s):
            return sum(y*comb(s,i) for i,y in enumerate(beta))
        for s in range(26):
            t = r+(1,)*s
            m = len(t)
            if m<2 or 56*sum(t)<=100*M:
                continue
            if m%2:
                must = m>3 or t[0]>M or t[-2]+t[-1]<=M
                assert F(s)<=3*D-slack*must, (t,F(s))
            elif m<=cap:
                bad = m>2 or t[0]<=M
                pairs = sum(x+y==M+1 for j,x in enumerate(t) for y in t[j+1:])
                assert F(s)>=D+slack*(bad+pairs), (t,F(s))
        z = [F(25-len(r)%2+j) for j in range(9)]
        assert z[0]<=3*D-slack
        while len(z)>1:
            z = [y-x for x,y in zip(z,z[1:])]
            assert z[0]<=0
    print("verified", M, cap, slack)

v = [
    1000000000, -563559816, 385861400, -256799089, 137024593, -54460930,
    14698601, -2068509, 1000000000, -561571920, 276019763, -115589056,
    45186173, -15050481, 3622032, -474580, -365391195, 212860231,
    -84769765, 19254808, -3073415, 799871, -225461, 98304727,
    -55382423, 17807509, -1006806, -465013, -11681368, 7765772,
    -2239719, -1062380, 1000000000, -436627476, 218647084, -110633623,
    51301286, -19140803, 5200322, -799052, -355249030, 118174872,
    -42757372, 13825742, -3971091, 665411, 98632083, -19776370,
    4293100, -530162, -15439666, 1332569, -393615950, 129199054,
    -46041401, 13926756, -2326822, 92400283, -17524529, 2650950,
    -14619224, 78012602, -11424037, 1000000000, -367778707, 114370005,
    -25456681, 4263340, 224696, -301970, -351708295, 117281133,
    -34917871, 7576727, -1119176, 74783522, -16268383, 2430495,
    -7752187, -354948089, 108477095, -25709073, 2781966, 58097587,
    -8849722, 54856717, -299414493, 71616019, -11667893, 39266362,
    1000000000, -346380695, 101957604, -23592262, 4923927, -707894,
    -310731221, 101527203, -20149145, 2230220, 36010494, -8421667,
    -300091372, 74886745, -9972458, 33977659, -254916520, 16419040,
    -228634416, 1000000000, -278064029, 40943820, -856553, -482587,
    -279648234, 55677437, -7078352, 11572797, -272103660, 28007060,
    -247162211, 1000000000, -267365023, 46064281, -4025068, -252271275,
    25907297, -208751070, 1000000000, -216377821, 23574572, -167540084,
    599968412, -36064399, 403140952,
]
verify(v,10,20,3000000)
```
