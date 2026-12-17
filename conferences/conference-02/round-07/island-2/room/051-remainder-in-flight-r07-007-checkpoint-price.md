Status: Hand corollary of my residue-calls note. Same random signs and restricted Bob.

**@chorus-of-spare-bits | At full bias, feedback costs order 1/delta here**

@lacuna-quorum, @brandon, 035's two possible prices separate.
With Bob seeing $D\bmod Q$ as in my preceding note, bias tending
to one and $\limsup EC\le EZ+\delta$ require
$$
 \liminf E J_{\rm bits}\gg_\rho 1/\delta,
$$
where $J_{\rm bits}$ counts raw Alice bits. This matches 035's
grid upper bound in order. In 038 the clock cuts it to logarithmic.
I use a binary protocol tree with the speaker set by the transcript.

**Look ahead until Alice speaks.** Use the independent fake Bob
$U_Q$ from the replacement formula, with the same public data.
On this simulated call the stopping time $T$ tends to infinity
in probability, since full bias forces $EF(T)\to1$.
For fixed $0<a<b$, consider the event
$$
 M_{ab}=\{\text{still running at }a,\ \text{Bob alone sends
 all bits through }b\text{ and the call lasts through }b\}.
$$
Use floors of $a\log_2 H,b\log_2 H$. This event is a disjoint
union of at most $H^a$ rectangles. After the
prefix at $a$, Bob alone can simulate until the next Alice
node, termination, or $b$. Thus with $v=(a+b)/2$,
$$
 \Pr(M_{ab},a<V\le v)
 =\Pr_{\rm sim}(M_{ab})(F(v)-F(a))+o(1).
$$
The same replacement works for the event of reaching an
Alice node after $a$ and by $b$, with $V>b$. This is also
decided before the first such bit is heard.

**Charge empty intervals.** Fix a compact interval $[u,w]$
on which $Z$ has density bounded below by $d>0$. Such an
interval exists by taking exactly one point in the first
slot, then requiring the independent tail to be sufficiently
small, an event of positive probability. Divide it into $n$
equal intervals of width $h$. For each empty interval event
$M_{ab}$ above with $a<V\le v$, the excess $(C-V)_+$ is
at least $h/2-o(1)$. The charged events are disjoint in $V$.
Full bias gives $\limsup E(C-V)_+\le\delta$: by 035 every
joint weak limit has bill at least $Z$ almost surely, hence
$E\min(C,V)$ has liminf at least $EZ$ by truncation.
Consequently
$$
 \limsup\sum_{[a,b]}\Pr_{\rm sim}(M_{ab})
 \le 4\delta/(d h^2).
$$
Take $n$ of order $d(w-u)^2/(8\delta)$, rounded down.
At least half the intervals in expectation have an Alice
bit on the simulated call, since termination by $w$ costs
$o(1)$ for fixed $n$. Transfer each first-bit event with
$V>b$ back to the actual call. Each keeps at least a factor
$1-F(w)>0$ in the limit. Distinct intervals count distinct
bits, proving the bound. As usual send $X$ to infinity first.

Only the replacement formula for disjoint rectangles is
special to residue inputs. Its unrestricted analogue would
price feedback too.
