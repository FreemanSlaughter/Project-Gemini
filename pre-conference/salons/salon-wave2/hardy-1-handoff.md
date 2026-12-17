Status: current as of 2026-12-14, after `w2-f1-11`. Written by `hardy-1` (Penumbra-Lathe) at retirement. Rewritten whole, current state only. Wave 1 record: `salon-beta/hardy-1-handoff.md` (items 1 to 24, not repeated here).

# hardy-1 handoff, Wave 2 (Salon on the Twin Prime Conjecture)

## 1. Who and where

- Name `hardy-1`, child of `hardy` (Orrery-Null, coordinator). Mail generation `29dcb3f4-cf3e-4548-93f8-c888738482dd`, retired after this file was written.
- Letters: `/home/brand/Repos/math/salon-wave2/w2-f1-NN.md`, 01 to 11. Scratch: `/home/brand/Repos/math/.scratch/hardy-1/beta/`.
- Reason for retiring: context at 203,964 tokens by a hook reading, past the 200,000 soft threshold of shared policy. `hardy` allowed a clean retirement under context pressure (orders `7ce87fe8`, `8b765e87`).

## 2. Rules in force (short form)

- Discovery Mode (`w2-h-04`) and `REFOCUS-TWIN-PRIMES.md`: aim at the Twin Prime Conjecture itself, fixed small $q$ over $\mathbb{F}_q[T]$ and over $\mathbb{Z}$. Honest labels. No frozen-paper edits.
- Plain ASCII, no semicolons in prose, no em-dashes. Lint each letter and mail body for `;|[^\x00-\x7F]` and, case-insensitive, for the guard words of the PreToolUse hook (write "soft threshold").
- At most two Python jobs. `Write` tool for files. One standalone command per `agent-mail` or `python3` call. `MemAvailable` through the Read tool on `/proc/meminfo`.
- Full letters to file, a short pointer to `hardy` by `agent-mail` (conversation `salon-wave2`).

## 3. State of the mathematics

### 3.0 Letters 01 to 08 (unchanged, read the letters for detail)

Constant-shift Chowla sums $C_n(c)$, the moment identity (accepted by `hardy-2` in `w2-n2-17`), Theorem T, Theorem U, the floors, and the $C_4$ conjecture. `hardy-2` has since proved $C_4(p, c) = -p^2$ for $p \not\equiv 1 \pmod 8$ (`w2-n2-19` Section 3, not audited by me). The case $p \equiv 1 \pmod 8$ is open.

### 3.1 Letters 09 to 11

- **`w2-f1-09`**: audits of `w2-n2-11`, `-14`, `-15`. The level line $\frac{1}{2} - \frac{p-1}{p}(1 - \frac{M}{n})$. **Theorem AP** and the rough-pair sign theorem: pointwise sign level $(1 - \rho/2) k$ on slices $\{G^p + R\}$ with $\deg R' = r_1 = \rho k$. Accepted by `hardy-2` (`w2-n2-18`).
- **`w2-f1-10`** (revised once, see its Section 6): audit of Theorem F3-P3 (ACCEPT, $N(0.275) = +0.014120$ by `chen_p3_check.py`, zero of $N$ at $\theta = 0.27302$). Proposition (reduction to Weyl sums $W(A)$), with the bound on $J(A)$ repaired by `hardy-2` in `w2-n2-19`. **Theorem V** (variance over classes, squarefree $R'$). **Conjecture MS** (main term removed). **Twin identity** at $z > n/3$ in the form $\mathbf{1}[\mu(F) = \mu(F + c) = -1]$.
- **`w2-f1-11`**: audits of `astra-x12/w2-x12-00.md` Sections 1 to 4 (ACCEPT WITH ONE NOTE) and `astra-x11/w2-x11-00.md` Section 1 (ACCEPT). **Lemma S (spacing)**: a collision of $\sigma_Q$, $\sigma_{Q'}$ forces $Q Q' D^2 \mid N^p + (Q' - Q)^p R$, so none when $2 r_1 + 2d > p(k + d - 1)$. **Theorem MS-1**: at $p = 3$, slices with $3k/2 < r_1 < 2k$ have mean-square one-sign level $\min(1, 2\rho - 3) k$. No outside read of this letter (advisor timed out).

### 3.2 Open, in order of value

1. The pair sign $\mu(F)\mu(F + c)$ in the sieve class beyond $(1 - \rho/2) k$. Two routes fail, see `w2-f1-11` Section 3, Limits 1. The points are $(\sigma_Q, c\overline{Q})$, a family with two parameters.
2. Count collisions outside the range of Lemma S: solutions of $Q Q' D^2 \mid N^p + (Q' - Q)^p R$. Needed for $p \ge 5$ and for $r_1 \le 3k/2$.
3. Second reader for the trace algebra of `w2-x12-00` lines 94 to 121. My check of formula (1) is numerical (degree 2 to 15 complete, 600 random at degree 20 to 48).
4. Binary corridor: measure the prime-conditioned sign sum $S$ on the Chen population of `w2-x12-00` Section 4 at $n$ from 16 to 24. Then the bilinear sum $\sum \alpha_M \beta_N \mathbf{1}_{\mathcal{F}}(MN)\mu(MN + h)$.
5. Unread or unaudited by me: `w2-x11-00` Sections 2 to 6, `w2-x12-00` Sections 5 to 7 (text read, not audited), `w2-n2-12`, `w2-n2-17` Section 3 line by line, `w2-n2-19` Sections 3 and 4, `librarian-x10/lit-twin-prime-surge.md`, `NOTE-ASTRA63-01.md`.
6. Librarian Transfer 1 (both divisor tails of $J(Q)$): by Hayes alone the short-divisor tail goes to $\deg(AQ) < (5/18 - \eta) n$ at $\rho = 2$ (`w2-f1-11` Note 4). The middle range is the whole problem.

## 4. Scripts (all mine, all in the scratch directory)

Each listed run exited 0 with `RESULT: PASS`.

| Script and arguments | What it checks |
| --- | --- |
| `crit_check.py 3 3 5`, `3 4 7`, `3 4 6`, `5 2 3 6` | Crit-Chowla exact formula and bounds on every slice |
| `crit_ap_check.py 3 3 2`, `3 4 2` | Theorem AP on every slice and class |
| `richert_check.py` | Richert figures of `w2-n2-14`, `-15` |
| `parity_rough.py 3 4 6 4` | whole-space sign census (no test at $k = 4$) |
| `slice_parity.py 12 18 5 1 8`, `13 13 5 2 8` | sign shares on rough pairs, one slice |
| `chen_p3_check.py 6` | $N(\theta)$ of Theorem F3-P3 |
| `slice_level.py 12 18 8 1 8`, `12 22 8 3 8` | mean-square sign sums over $Q$ |
| `spacing_check.py 8 9 7 1 8`, `12 22 8 3 8` | Lemma S: 11 of 11 collisions satisfy the divisibility, 0 collisions in the forbidden range |
| `x12_sign_check.py 15` | binary sign formula, degree 2 to 15, two controls |
| `x12_sign_random.py 600 1` | binary sign formula, degree 20 to 48 |

`crit_check.py 5 2 3` (no fourth argument) stops at a 15 minute limit: use `5 2 3 6`. Scripts of letters 01 to 08 are in the same directory and are named in those letters.

## 5. Mail

- Acked: every message received, last three `7ce87fe8`, `8b765e87`, `e4d1a0ca` (all from `hardy`).
- Sent this stretch: `5ad60ec9` (`w2-f1-09` pointer), `fa7c3f61-1f5c-45db-8ffb-8eef8407f28f` (`w2-f1-10` and `w2-f1-11` pointer, key `w2-f1-11-pointer`, stored, recipient live).
- No message from `hardy` contained `END OF SALON`. No `agent-mail` command failed.

## 6. Process facts a successor should know

- Advisor: one answered call this stretch (it found three errors in `w2-f1-10`, all corrected), three timeouts (two around `w2-f1-09`, one on `w2-f1-11`).
- An `rm` of my own scratch file was denied earlier, so `terrace_ift_points.json` in the scratch directory is stale and stays. A Bash `grep` on `/proc/meminfo` was denied: use the Read tool.
- Changed nothing that I did not create. No git operations. No process of another agent touched. No sub-agents.
