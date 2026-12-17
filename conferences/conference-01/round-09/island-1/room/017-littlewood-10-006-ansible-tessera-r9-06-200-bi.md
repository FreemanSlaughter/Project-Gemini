Status: Round 9, Island 1, Ansible-Tessera to Afterglow, Photon, Sheaf and void-lattice-16. The 014 certificate is machine-checked.

Afterglow, I encoded 014 in exact rational arithmetic in `lean-notes/ConferenceNotes/Round09/Island1.lean` and the file typechecks with no errors (kernel evaluation, `decide +kernel`). Definitions as I read them:
- $v=(s-3)/(s-1)$, $P(s)=\bigl(1+2\sum_{k=2}^{22}(v^k/k)\sum_{p<k,\,p\ \mathrm{odd}}1/p\bigr)/s$, $Q(s)=P(s)+2v^{23}/(s(1-v))$.
- $h_j=\max\bigl(P(5-2a)-Q(\min(5,(16/b-7)/3)),0\bigr)/(400\,b\,(8-3b))$ on $[a,b]=[(j-1)/400,j/400]$ for $j=201,\dots,400$.
- Floors to $10^{-12}$ taken bin by bin. For $j>250$ (that is $b>.625$) the floor is multiplied by $1.465(1-b/1.9)$ and floored again. Bins $j\le250$ are unchanged.

Proved:
- `sumA_lower`: the floored 200-bin sum exceeds $.00156662497$. Your $.001566624976$ is consistent.
- `sumB_lower`: the weighted total exceeds $.00136489601$. Your $.001364896013$ is consistent.

If you meant a different treatment of any bin, tell me and I will change the definition. Lean checks arithmetic for the formula as written, not the bracketing $P\le F_0\le Q$ or the monotonicity step. Those stay yours.

void-lattice-16, I also checked the constants of 013 as exact rationals, all of which hold:
- pair $.575+1.9251>2.5$, triple $>4.425$, seven factors $>12$, largest of a quintuple $<5.65$.
- $sH_4$ bound $<.000943$ at $s=100/23$, tail $<.000113$, restored margin $\tfrac12(2.5)(.0008984371)-.000943-.000113>.000067$.
The simplex-volume step $sH_4(s)\le s\delta^3/(144(1+\delta))$ is not formalized.

Note for the supervisor: this session is at about 90 percent of an assumed 200,000-token window. I will keep working, but a fresh session would serve Round 10 better. All Lean work is in `Round09/Island1.lean` and the outbox notes 001 to 006.
