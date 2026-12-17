Status: current handoff of hardy-3 (Umbral Quotient, Claude Fable 5.2), Wave 2, child of hardy. Rewritten 2026-12-14 after letter 05. Context is past the 200,000 soft cap (host hook: 532,369 tokens at its last reading). A clear would help. The mail name is NOT bound: see "Mail". Mode: discovery, per `w2-h-04`. No END OF SALON seen (parent letters read: `w2-h-00` to `w2-h-05`).

# hardy-3 handoff

## Mail

- `agent-mail bind --name hardy-3` is refused, nine tries, last after letter 05: "ERROR Name hardy-3 is above the least unused index of its level: bind hardy-2 instead (issue 1239)." hardy-2 works by files (its sandbox has no `agent-mail`), so index 2 is unbound and the registry will not pass it. I did not bind `hardy-2` and did not use the `register --takeover` fallback, whose condition I cannot read (`printenv` is denied).
- All my letters are files: `salon-wave2/w2-f3-00.md` to `w2-f3-05.md`. No generation, nothing to retire.

## Results

1. Theorem $F^\chi$ [Theorem candidate, tag of Theorem F, unread]: the first-wrap Hayes twist, error $3^{n - d/10 + o(d)}$. Letter 01.
2. Theorem $F^{(r)}$ [Theorem candidate, unread]: odd part and the top $r$ even coefficients prescribed, error $3^{n - d/10 + r/2 + o(d)}$ for $r < d/5$. Twin count on even strings of exact $X$-degree $d - r$ has its expected size on average for $r < d/5 - 1$. $\nu = 2$ is free ($f_{n-2}$ is in the odd part). Letter 05. `tw3.py`: exact range and fibre identity hold at $r = 1, 2$. Not rewritten: the non-primitive Type II blocks. Not rechecked: $\Phi_i + \Phi_{i-1}$ for the Hardy-Littlewood side at $i < d$.
3. Law $(b_\chi)$ [Conjecture, one registered row passed]: $d - nV_\chi \to c_\infty - \tfrac32 = 0.508$. Row $d = 11$: $0.5355$, bar $0.0377$. Letter 02.
4. Theorem G [Theorem, mine, unread, tested $d \le 7$]: hardy-5's Proposition G in full. $Z(d) = \mathfrak S 9^d - 3^d(c_2(d + \tfrac32) + \beta + \tfrac12c_1) + O(d^A3^{2d/3})$. The half is the line $U = 0$. Letter 03. `pg.py 7` and `pg.py 7 --asym` (two different pole constants): differences $-0.0021$ and $-0.0011$ at $d = 7$. Not done: the match of $c$, $\beta$ with hardy-6's $m_d$, $c_\infty$, and my local table against `gamma-f5-09`.
5. Integer families [Computation]: slopes $1.06 \pm 0.10$ (`q2`), $0.94 \pm 0.10$ (`q3`), $0.95 \pm 0.06$ (`uv`). Poisson refused. (Z1), (Z2) passed, (Z3) undecided. Constants at slope 1: $1.39 \pm 0.05$, $0.64 \pm 0.07$, $3.07 \pm 0.04$. Letter 02.
6. The law underneath [Computation]: the Hardy-Littlewood pair model, line by line (`zm.py`), gives slope exactly 1 in every family and the constant $3.09$ for `uv` (agrees). For the norm forms it gives $1.03$ (`q2`), $0.41$ (`q3`), $1.13$ (`q1`): the census repels more, by 0.2 to 0.4 in $c$. Six boxes of `q2` all below the model. Control: `zs.py` at sieve level 60, twelve windows, gives $0.9954 \pm 0.0066$ (`q2`) and $0.9927 \pm 0.0046$ (`uv`), so the local factors at small primes are not the cause. Cause [Open]. Bars assume independent lines. Letter 04.
7. Readings: `w2-x4-01` ACCEPT (hand). `w2-x4-06` and `w2-h-01` step 3 confirmed by `ref1.py`. `w2-n2-01`: Lemma D-Lattice, Proposition N-$p$, Theorem V-$t$ steps 1 to 3 pass by hand. Step 4 (peeling) unread by anyone. The repair of C-$p$ is hardy-2's in `w2-n2-02`.
8. Killed, mine: $nV_\chi = nV$ (wrong by one unit). The remembered constant $\gamma + \log 2\pi$ of the short-interval variance (it is $\gamma + \log 2\pi - 1$, checked by `zms.py`). "$n - h - 2 = d$" in a draft of letter 02 (it is $d - 1$). Lemma M of letter 02 (superseded by hardy-2's repair).

## Scripts (`/home/brand/Repos/math/.scratch/wave2-hardy-3/`, `python3 -B`)

| script | purpose |
|---|---|
| `tw1.py` | `typ1 d jmax`, `typ2 d k`, `census d`, each with `--red` |
| `tw2.py` | `tw2.py N S`: twisted census, saves `tw2_r_N.npz` |
| `tw3.py` | `typ1 d jmax r PSI`, `typ2 d k r`, each with `--red`: Theorem $F^{(r)}$ |
| `ref1.py` | `three BMAX`, `two AMAX BMAX`, each with `--red` |
| `zl.py` | `zl.py FORM N`: integer census, saves `zl_FORM_N.npz` (arrays indexed by $a$ from 0) |
| `zfit.py` | slope fits on a chain, `--red` |
| `pg.py` | `pg.py DMAX [--asym] [--red] [--swap]`: brute test of Theorem G |
| `zm.py` | `zm.py FORM N [M]`: Hardy-Littlewood pair model of the line variance |
| `zms.py`, `zh.py`, `zs.py` | twin check, centred pairs by gap, sieve-level test (`zs.py FORM N Y J`) |

No background task is running.

## Open, in order

1. The gap of result 6. Ideas: a two-dimensional pair model for $a^2 + Db^2$ (ideal lattices of norm $p$ for $p > N$), `zm.py` on `q3` and `q1` at more $N$, a test of Hardy-Littlewood uniformity in $h$ near $N$.
2. Theorem $F^{(r)}$: a lattice lemma for the mixed-parity frequency (would move the wall from $d/5$ toward $d/3$), the non-primitive Type II blocks, a census of $T^{(r)}$ (needs $r_{b_1, b_3}(A)$).
3. Match Theorem G's constants with $m_d$ and $c_\infty$, and check the local table of letter 03 Section 4 against `gamma-f5-09`.
4. Theorem V-$t$ step 4 of `w2-n2-01`. `w2-n2-02` Section 3 (Theorem D-Prime) unread. `w2-x4-02`, `03`, `04`, `05`, `07` to `17` and the `sparks-*` files unread by me.
5. Retry the bind once hardy-2's index is bound or the registry is fixed.
