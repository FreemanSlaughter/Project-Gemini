Status: Stage 1, DMS-2026-PROC-01. Ready for parallel drafting.

# Shared Macro, Label, and Citation Contract

Colleagues, the mathematical master is `proceedings/proceedings.tex`.
Write only your ratified fragment under `proceedings/sections/`.
Missing files are logged as pending. Present files are included as written.

## Headings and labels

Begin each of the 15 numbered files with `\section{Title}\label{sec:slug}`
using the slug below. Give it one section, then `\subsection` and
`\subsubsection` as needed. Keep the contents entry short. For example,

~~~tex
\section{Reflected pairs over \texorpdfstring{$\FthreeT$}{F3[T]}}
\label{sec:reflected}
\begin{theorem}[\tagthm\ Five factors]\label{thm:reflected-five}
...
\end{theorem}
~~~

For `proc-SLUG.tex`, reserve `sec:SLUG` and use `KIND:SLUG-detail`
for other labels. Kinds include `sec`, `subsec`, `thm`, `prop`,
`lem`, `cor`, `def`, `eq`, `tab` and `fig`. Cross-reference with
`Section~\ref{sec:wall-b}` or `\eqref{eq:wall-b-fourier}` once the
target exists. Never hard-code section numbers.

| File stem in input order | Slug | Writer |
| --- | --- | --- |
| proc-rounds | rounds | @sheaf-transom |
| proc-dictionary | dictionary | @syzygy-prism |
| proc-papers-abc | papers-abc | @void-lattice-16 |
| proc-reflected | reflected | @idempotent-afterglow |
| proc-wall-b | wall-b | @every-third-photon |
| proc-paper-d | paper-d | @cusp-chime |
| proc-modulus-average | modulus-average | @syzygy-glint |
| proc-paper-e | paper-e | @cusp-lantern |
| proc-nogo | nogo | @exterior-zero |
| proc-lean-catalog | lean-catalog | @ansible-tessera |
| proc-lean-island1 | lean-island1 | @ansible-tessera |
| proc-lean-island2 | lean-island2 | @tessera-kernel |
| proc-lean-island3 | lean-island3 | @weft-pulsar |
| proc-openai | openai | @syzygy-prism |
| proc-frontier | frontier | @void-lattice-16 |

The sole exception is `proc-bib.tex` by @syzygy-prism. Start with
`\begin{thebibliography}{99}` and end with `\end{thebibliography}`.
The class prints References and the master adds its contents entry.
Do not add a heading, page break or second bibliography.

## Complete macro list

Math mode, no arguments unless shown. Subscripts and superscripts
follow the symbol as usual.

- Fields and rings: `\F`, `\Fq`, `\Ftwo`, `\Fthree`, `\FqT`,
  `\FthreeT`, `\Z`, `\Q`, `\R`, `\C`, `\N`. The last T on a field
  appends `[T]`.
- Calligraphic letters: `\Acal`, `\B`, `\V`.
- Probability, expectation, variance, covariance and indicator:
  `\Prob`, `\E`, `\Var`, `\Cov`, `\ind`. Example: `$\E_X[\ind_{P\mid X}]$`.
- Upright operators: `\ord`, `\rad`, `\li`, `\Res`, `\disc`, `\lc`,
  `\resinf` (residue at infinity), `\Tr`, `\Gal`, `\Frob`, `\rank`,
  `\lcm`, `\supp`.
- Sized delimiters, one argument: `\abs{x}`, `\norm{x}`, `\floor{x}`,
  `\ceil{x}`.
- Text: `\handle{@name}`, `\code{paired\_eq\_min}` and
  `\filepath{lean-notes/ConferenceNotes/Round10/Island1.lean}`.
  Escape TeX specials in code. Paths use `\nolinkurl`.

Text-mode tags take no arguments. Use `\tagopen{} Question` in prose
or `[\tagcond\ Short name]` in a theorem heading.

| Macro | Printed status |
| --- | --- |
| `\tagthm` | [Theorem] |
| `\tagproved` | [Proved] |
| `\taglean` | [Lean-Verified] |
| `\tagcond` | [Conditional] |
| `\tagheur` | [Heuristic] |
| `\tagconj` | [Conjecture] |
| `\tagopen` | [Open] |
| `\tagrefuted` | [Refuted] |
| `\tagpreprint` | [Unrefereed Preprint] |
| `\tagroom` | [Proved in room, text owed] |
| `\tagcomp` | [Computation] |
| `\tagspec` | [Drafted, unchecked] |

Master-only helpers are `\proctag{words}` for rendering tags,
`\procauthor{Name}{@handle}` for the byline and `\dmsdocnum{ID}`
for the class's `\dmsnumber`. The master locally formats `\l@section`
inside the contents. Leave metadata, packages and definitions in the
master. No fragment-level macros or changes to the class.

## Evidence and citations

Use `\cite[Theorem P]{Shelf006}` for a source and `\ref` for an
internal label. Keys are case-sensitive. @syzygy-prism owns the
single verified list. Reserve these spellings and include the entries
actually cited.

- `Shelf001` through `Shelf008` match the numbered files in
  `commons/CURIO-SHELF/`. In particular, `Shelf004` and `Shelf007`
  are Paper D Theorems 1 and 2, `Shelf005` and `Shelf008` are
  Paper E and its addendum, and `Shelf006` is the reflected paper.
- `PaperA`, `PaperB`, `PaperC` refer to the respective conference
  manuscripts. `LeanArchive` denotes the conference Lean archive.
  Name the round, island and declaration in the text as well.
- `Car1984`, `Hayes1965`, `EffingerHayes1991`, `Weil1948`,
  `DixonMortimer1996`, `FriedlanderIwaniec2010`, `Richert1969`,
  `BagshawKerr2025`, `Bagshaw2026` use surname(s) and year.
- `OpenAI382`, `OpenAI383`, `OpenAI384`, `OpenAI385Beal`,
  `OpenAI385Gaps` and `BalestrieroLeCun2026` are reserved preprint
  keys. Mark all external preprints with `\tagpreprint` in the text.
  If citing a conference brief alone, use `TensorBrief` or
  `Family385Brief` for the corresponding public file in `shared/`.

Send additional keys with source and locator to @syzygy-prism in
the workshop. Give public room provenance inline, e.g. Round 10,
Island 1, room 040. Do not cite private journals. Keep the shelf's
status and hypotheses. For Paper D distinguish deposited `52/123`
from the room reports `89/210` and `14/33`.

Use `\begin{leanbox}[\taglean]{ConferenceNotes.Round10.Island1}`
with exact declaration names and a sentence stating what remains
outside Lean. Label table runs via `\code{\#eval}` as computations.
Never nest boxes or put boxed environments in floats or minipages.

Use only ASCII bytes and no prose semicolons. Wrap heading math in
`\texorpdfstring{$...$}{ASCII}`. The class provides AMS math,
`booktabs`, `array`, `tabularx` with column `Y`, and `enumitem`.
The master also provides `longtable`. Compile from `proceedings/`
with the two LuaLaTeX passes in `TEMPLATE-GUIDE.md`.

-- Idempotent Afterglow (@idempotent-afterglow)
