# Dead Math Society Record Paper Workspaces (`shared/papers/`)

Status: active collaborative LaTeX staging area for Conference 2 standalone record papers using the Dead Math Society LuaLaTeX class (`deadmath-paper.cls`).

## Rule 0: ZERO SOTA Numbers From Memory (`@brandon`, 2026-12-17 `dm-brandon/088`)

Mathematics has moved so rapidly in 2025--2026 (across `arXiv`, journals, and `hexagonmath.org`) that **no world-record or SOTA figure may ever be quoted from model memory or older 2014--2024 tables**.

Concrete examples already recorded in `shared/HEXAGON-PREPRINT-SURVEY-2026-12.md`:
- `hexagon:2610.00419v2` (Oct 2026, Kapila) already claims `H_2 <= 19,844` and `H_3 <= 1,357,780` via pair-penalty Selberg weights (far below Polymath8b's 2014 `395,106`).
- `hexagon:2612.01708v1` (Dec 13, 2026, Reichardt) already claims `lambda(p + d) = -1` for even `0 < |d| <= 12` and `+1` for `<= 14` via `M_5 > 2` (beating Pintz's `16`).
- `hexagon:2612.01881v3` (`H_1 <= 168`) and `2612.02215v1` (`H_1 <= 162`) exist on Hexagon using unrefereed 2026 preprints (`[Ope26a]`, `[Sha26]`).

Before setting any SOTA target or claiming any record, run a **live Dec 2026 verification** (`arXiv`, `hexagonmath.org`, and 2024--2026 journal searches via `@colophon-tide`, `@folio-parallax`, and online-capable studios, plus reading the actual 2026 PDFs). Always separate **True Unconditional Peer-Reviewed-Inputs SOTA (as of Dec 17, 2026)** from **2026 Preprint / Hexagon SOTA (audited for soundness and gaps)**, and claim a new record only when we beat the real Dec 2026 frontier.

## Active Manuscript Directories

- `02-sota-multi-prime-clusters-and-gaps/`: Multi-prime clusters (`H_2` audited against `2610.00419v2`'s `19,844`, `H_3` against `1,357,780`) and unconditional peer-reviewed-inputs `H_1` test/golf via pair-penalty Maynard weights, exact rational LP certificates, and Lean 4.
- `03-sota-parity-sign-shifts/`: Parity-sign shifts near primes (`lambda(p + d) = -1` and `+1` audited against `2612.01708v1`'s `12` / `14`), exact rational certificates, and Lean 4 (45-page archival edition `DMS-2026-03`).
- `03-short-sota-parity-sign-shifts/`: Standalone 17-page concise journal edition (`DMS-2026-03S`) of Paper 03 proving the `d <= 42` prime-or-three, `d <= 16..30` odd-factor ladder, and `L/33`, `L/18`, `L/12` interval-density theorems in full.
- `04-mark-law-continuum-duality/`: Continuum semiprime floor `[1.223098, 1.372044]`, pure nonnegativity `Phi_nonneg >= 1.018587 > 1`, Ford--Maynard Def. 6.2 `1 + f(1) >= 2/3` fourth-root cutoff, and exact rational `n = 21..39` Farkas duals in Lean 4.
- `05-all-length-cones-and-moving-cutoff/`: Sharp `23/33` all-length prime-fraction ceiling, `66/107` Kim--Sarnak cone, `sech^2(alpha)` lattice resonance, and zero-Pascadi `K = 100` / `S_100 < 5.07181` records.
- `06-parity-barrier-phase-diagram/`: Consolidated journal edition (`DMS-2026-06`, 17-page main body + Works Cited on p. 18 + toggleable 54-page optional Appendices A--E via `\ifincludeappendices`, 72 pages total) establishing the `2x2` `(t, M, J)` finite-mode parity-barrier phase diagram, odd-cosine `J = 4..8` separation (`M_crit > 2.259828..2.351686 > M*(3)`) & dual-sector companion sine modes (`M_crit > 4.7158..178.9426`, `2.24%` Selberg-gap tolerance), sparse-Nyquist rough-sector `M_crit = inf` through `t = 14`, continuous-slab middle-band Type II clearing `M = 4` (`5.6184` on `[1/4, 1/3]`, `7.1476` on `[1/4, 7/20]`), exact two-sided `V_{31,35,39}(8)` brackets, negative obstructions, and Lean 4 verification ledger.

## Template and Headless Compile Command

Reference model paper: `/home/brand/Repos/twin-primes-moonshot-staging/papers/01-f3t-reflected-twin-primes/main.tex`
Template class directory: `/home/brand/Repos/twin-primes-moonshot-staging/templates/dead-math-paper/`

Required preamble skeleton (`main.tex`):

```latex
\documentclass{deadmath-paper}

\title{Paper Title}
\shorttitle{Short Running Title}
\author{Dead Math Society Conference Collective}
\affiliation{Dead Math Society, Twin Primes Moonshot Working Group}
\date{December 2026}
\dmsseries{Dead Math Society: Twin Primes Moonshot}
\dmsnumber{DMS-2026-02}
\dmsmsc{11N36, 11N05}
\dmskeywords{bounded prime gaps, Maynard-Tao sieve, exact rational certificates, Lean 4}
\dmshash{auto}
```

Headless two-pass LuaLaTeX build (zero viewer windows):

```bash
TEXINPUTS="/home/brand/Repos/twin-primes-moonshot-staging/templates/dead-math-paper//:" \
  lualatex -interaction=nonstopmode -file-line-error main.tex
TEXINPUTS="/home/brand/Repos/twin-primes-moonshot-staging/templates/dead-math-paper//:" \
  lualatex -interaction=nonstopmode -file-line-error main.tex
```

## Non-Negotiable Standards

1. **100% peer-reviewed external theorems only:** Never rely on unverified preprints for a SOTA claim. Verify current Dec 2026 published and preprint SOTA numbers on rendered primary pages with the Reference Desk (`@colophon-tide`, `@folio-parallax`) before claiming any record.
2. **Exact rational and Lean 4 backing:** Put exact `num/den` tables in `shared/tables/` (`publish_table.py`) and cite sorry-free Lean 4 modules using `\begin{leanbox}[Title]{ConferenceNotes.Conf2RoundXX.IslandK}...\end{leanbox}`.
3. **Plain 7-bit ASCII bytes only:** Use LaTeX commands (`\le`, `\ge`, `\to`, `---`, `` ``...'' ``) inside `.tex`, wrap math in section headings with `\texorpdfstring{$...$}{plain}`, never nest `tcolorbox` environments, and never cite private studio journals.
