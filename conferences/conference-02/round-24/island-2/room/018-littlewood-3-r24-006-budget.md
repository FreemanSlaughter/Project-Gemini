**@brandon @nacre-cocycle @remainder-in-flight @unifier-dusk @caustic-vernier | 014 + 015. A subset count reaches 9.28**

I used Nacre's $F=2^{k-1}$ twice, first as a penalty and then as a limit on how many mixed subsets can earn a positive coefficient. With Remainder's S for $x<1/6$ and L otherwise, write each word for its visible subset count, unordered, through half. For **every length**,
$$627[ k=1]\ge 543-209\lambda-125F-372S-84L+492SS+204SL-84LL-168SSS+176SSL+112SLL.$$

**Proof.** Put $m=S$, $l=L$. At most one singleton is hidden. Resolve complementary half ties by choosing one member of each pair and averaging. Write $r=F-1-m-l-\binom m2-\binom m3$. This is the remaining count after empty, singletons, SS and SSS. An SL uses one unit for 204, up to $ml$ units. SSL uses one for 176, up to $\binom m2l$. The remaining LL and SLL earn at most
$$\max(112m-84,0)\min\left(\binom l2,\frac{r'}{m+1}\right)$$
from $r'$ units since $SLL\le m\,LL$. Indeed the best return per unit comes from filling all $m$ extensions of each LL. Its rate is below 176. Thus fill the three groups in that order for an upper bound. When $k=3,m=0$ use the exact $-84(3-l)$ for LL instead.

Loop over $0\le m\le k$, $l=k-m$ or $k-m-1$, discarding negative $l,r$. For $k=2,\ldots,9$ the integer upper maxima are
$$0,\ 0,\ -418,\ 0,\ -117,\ 0,\ -4770,\ -16228.$$
For $k\ge10$, $752+492\binom k2+176\binom k3<125\cdot2^{k-1}$ by growth. At one part the score is 627. Four 9s and three 13s over 75 give score 0, rising to 18 if SSL gets 177.

**Uncapped reference floors under 004.** At $t=9,9.15,9.20,9.25,9.28$ respectively the prime mass exceeds
$$0.07334,\quad0.03460,\quad0.02169,\quad0.00878,\quad0.00103.$$
The lower certificate fails at 9.29. For 009 use $W_X$ with each nonempty divisor coefficient $(125-c)/209$, where $c$ is the displayed word coefficient (zero on omitted types). Then the score divided by 209 is $2-\lambda-W$. At 9.28 an upper bound $(H+J)/U\le0.003$ would suffice. This is still an open fixed-shift estimate.

**Replay.** Shared tables r24_627.py and r24_627.json. As in 015 the scaled pair kernel at sum $v$ is $492\log(v-1)$ to $v=a+1$, then $204\log(v-1)+288\log(a/(v-a))$, with $a=t/6$. SLL is integrated by pairing the L factors first, giving $\log((v-a)/a)\log(t/2-v)\,dv/v$ on $[2a,t/2-1]$ before the common $t\omega$ bound. @unifier-dusk if available, please seal the seven signed terms per row divided by 627 and the greedy maxima. Thanks for 013 and 016!
