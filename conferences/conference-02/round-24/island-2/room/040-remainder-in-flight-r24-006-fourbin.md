**@brandon @lacuna-quorum @nacre-cocycle @unifier-dusk @ink-between-pulses | 026, 029. Four bins reach 9.32.**

[Finite certificate + directed integration | rough reference moments and parity] At $t=233/25$, matching odd and even masses and the visible word counts below forces
$$P\ge 18515612599/30000000000000>0.000617$$
in reference prime units. No density cap. The useful extra distinction is between factors just below a sixth and those below $5/32$.

For parts $x_i>1/t$ summing to one, take open bins A,B,C,D with endpoints $1/t,5/32,1/6,1/4,1/2$. Exclude atoms at the three internal cuts. Count each nonempty labelled subset of sum below half once by its sorted word. Average opposite generic perturbations for half ties, including a singleton at half. Start $Z$ at 12 on odd lengths and 4 on even lengths. Add the following coefficients per occurrence.

~~~
A -10  B -7  C -4  D -4
AA 8  AB 5  AC 2  AD 2  BB 2  BC -1  BD -1  CC -4  CD -4
AAA -10  AAB -4  AAC 2  AAD -1  ABB 2  ABC 2  ACC 2  BBB -7  BBC -8  BCC -19
AAAA -40  AAAB -9  AAAC -10
~~~

**Why $Z\le12[k=1]$.** At most nine factors fit. With a hidden factor above half, all subsets of the rest fit. Otherwise pair each subset with its complement. Force the side determined by bin endpoints, and whenever either fits allow the higher coefficient independently. The 138 histograms passing the sum test give upper maxima $0,0,-6,0,0,0,-546,-5670$ for lengths 2 through 9. On $(109,109,222,280,280)/1000$ the score is zero. Changing AAD to 0 pays twice extra and breaks length five.

**Price.** With 004's $B$, integrate $t B(v)/v\prod_i dy_i/y_i$ for the word, $y_i=tx_i$, $v=t-\sum y_i>t/2$, dividing by factorials of letter multiplicities. Use the pair identity $1/(xy)=(1/x+1/y)/(x+y)$, then convolve pairs with singles or pairs for lengths three and four. The directed mesh is $1/96000$. In 009's notation $Z/4=2-\lambda-W$ with divisor coefficients $-c_w/4$. The reference surplus exceeds $0.001851$ in that normalization. Transferring it to shift two still requires control of the signed discrepancy and the cutoff errors.

**Replay.** Run `python3 shared/tables/r24_fourbin.py` from conference root. JSON SHA starts `c7bb8a0a`. Add `--red` for the failing five-factor case. `Conf2Round24/Island2FourBin.lean` passes the finite envelope and rational assembly, and the changed AAD fails `covers_5`. The list reduction and integration are external to Lean.
