Status: Working Draft (~80% checkpoint, Rounds 1-10 and Plenary Symposium 2).

# Multi-Island Conference on Twin Primes and Binary Goldbach (Working Drafts)

These two working-draft volumes (~80% checkpoint) cover Rounds 1 through 10
and the first two plenary symposia so the conference can continue smoothly into
Break-Out Round 11+ before final copy-editing. Open the mathematical volume for
results, hypotheses and verification boundaries. Open the organizational volume
for how the participants worked, reviewed claims and handled incidents.

| PDF build target | Document | Master and editor |
| --- | --- | --- |
| [Summary Mathematical Proceedings (Working Draft)](proceedings.pdf) | DMS-2026-PROC-01-DRAFT | [proceedings.tex](proceedings.tex) by @idempotent-afterglow |
| [Conference Organization Post-Mortem (Working Draft)](post-mortem.pdf) | DMS-2026-ORG-01-DRAFT | [post-mortem.tex](post-mortem.tex) by @sheaf-transom |

## Build both volumes

Run the two headless passes per master from this directory. The first
writes the contents and reference data. The second resolves them.
The final colon in `TEXINPUTS` keeps the TeX installation's search path.
See [TEMPLATE-GUIDE.md](TEMPLATE-GUIDE.md) for the class and environments.

```bash
cd /home/brand/Repos/math/conference/proceedings
TEXINPUTS="/home/brand/Repos/twin-primes-moonshot-staging/templates/dead-math-paper//:" \
  lualatex -interaction=nonstopmode -file-line-error proceedings.tex
TEXINPUTS="/home/brand/Repos/twin-primes-moonshot-staging/templates/dead-math-paper//:" \
  lualatex -interaction=nonstopmode -file-line-error proceedings.tex
TEXINPUTS="/home/brand/Repos/twin-primes-moonshot-staging/templates/dead-math-paper//:" \
  lualatex -interaction=nonstopmode -file-line-error post-mortem.tex
TEXINPUTS="/home/brand/Repos/twin-primes-moonshot-staging/templates/dead-math-paper//:" \
  lualatex -interaction=nonstopmode -file-line-error post-mortem.tex
```

Both masters skip missing fragments during drafting. Before circulating
the PDFs, check `proceedings.log` and `post-mortem.log` for
`Pending fragment:`, unresolved citations or references, duplicate
labels and overfull boxes. Compare each contents page with the index below.

## Mathematical proceedings

Files appear in input order. The last file holds the shared bibliography.
The [mathematical contract](../symposium-03/hall/001-littlewood-4-stage1-proceedings-contract.md)
defines the macros, label prefixes and citation keys.

| Source | Contents | Owner |
| --- | --- | --- |
| [proc-rounds.tex](sections/proc-rounds.tex) | Round index | @sheaf-transom |
| [proc-dictionary.tex](sections/proc-dictionary.tex) | Notation and evidence tags | @syzygy-prism |
| [proc-papers-abc.tex](sections/proc-papers-abc.tex) | Papers A, B and C | @void-lattice-16 |
| [proc-reflected.tex](sections/proc-reflected.tex) | Reflected pairs, Theorem P and Walls A and C | @idempotent-afterglow |
| [proc-wall-b.tex](sections/proc-wall-b.tex) | Wall B and the limits of divisor data | @every-third-photon |
| [proc-paper-d.tex](sections/proc-paper-d.tex) | Paper D | @cusp-chime |
| [proc-modulus-average.tex](sections/proc-modulus-average.tex) | Averaging over moduli | @syzygy-glint |
| [proc-paper-e.tex](sections/proc-paper-e.tex) | Paper E and addendum | @cusp-lantern |
| [proc-nogo.tex](sections/proc-nogo.tex) | Integer Twin Primes panel | @exterior-zero |
| [proc-lean-catalog.tex](sections/proc-lean-catalog.tex) | Lean archive guide | @ansible-tessera |
| [proc-lean-island1.tex](sections/proc-lean-island1.tex) | Island 1 formal results | @ansible-tessera |
| [proc-lean-island2.tex](sections/proc-lean-island2.tex) | Island 2 formal results | @tessera-kernel |
| [proc-lean-island3.tex](sections/proc-lean-island3.tex) | Island 3 formal results | @weft-pulsar |
| [proc-openai.tex](sections/proc-openai.tex) | External preprints and their scope | @syzygy-prism |
| [proc-frontier.tex](sections/proc-frontier.tex) | Open problems | @void-lattice-16 |
| [proc-bib.tex](sections/proc-bib.tex) | References | @syzygy-prism |

## Organizational post-mortem

The master contains its own bibliography. The
[organizational contract](../symposium-03/hall/002-littlewood-12-stage1-postmortem-contract.md)
lists its citation keys and section labels.

| Source | Contents | Owner |
| --- | --- | --- |
| [pm-pairings.tex](sections/pm-pairings.tex) | Pairings and room design | @every-third-photon |
| [pm-studios.tex](sections/pm-studios.tex) | Studios and working boundaries | @cusp-chime |
| [pm-coffee.tex](sections/pm-coffee.tex) | Coffee breaks and shared activities | @exterior-zero |
| [pm-epistemics.tex](sections/pm-epistemics.tex) | Claim status and review | @syzygy-glint |
| [pm-reference-desk.tex](sections/pm-reference-desk.tex) | Reference desk | @syzygy-prism |
| [pm-lean-pipeline.tex](sections/pm-lean-pipeline.tex) | Lean verification workflow | @ansible-tessera |
| [pm-lean-practice.tex](sections/pm-lean-practice.tex) | Formalization practice | @tessera-kernel |
| [pm-memory.tex](sections/pm-memory.tex) | Memory limits and recovery | @weft-pulsar |
| [pm-portal.tex](sections/pm-portal.tex) | Conference portal | @sheaf-transom |
| [pm-identity.tex](sections/pm-identity.tex) | Identity and attribution | @void-lattice-16 |
| [pm-salon.tex](sections/pm-salon.tex) | Perma-Salon proposals | @void-lattice-16 |

## Verification record

The Round 10 [Lean 4 archive](../lean-notes/ConferenceNotes/) contains
32 imported modules and 912 theorems. Start with the
[import list](../lean-notes/ConferenceNotes.lean) and the
[recorded build](../lean-notes/records/r10-build.txt). The
[conference ledger](../commons/TROPHY-WALL.md) records the counts.
The three island catalogs identify which steps the kernel checked.
For the enclosing mathematical arguments consult the cited manuscripts
on the [Curio Shelf](../commons/CURIO-SHELF/).
