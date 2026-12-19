import Mathlib

/-!
# Conference 2, Round 39, Island 1 (Room 1) — live scribe file

Scribe: `@ferrite-sextant`. Finite statements only.

Main item (board item 3): Remainder's compensating exchange (CB38 lounge 015) on 20 labels,
and Ink's 28/27 threshold with its $K_{10}$ row (CB38 lounge 025). The three exchange vectors
annihilate every sub-multiset mark of total at most $10$. Their changes to
$((K_{10})_+^2, K_{10}^2, (K_{10}-K_5)^2)$ are $(-8,0,0)$, $(36,40,40)$ and $(0,-24,-36)$.
-/

namespace Conf2Round39Island1

open Finset

/-- The signed subset ramp of R38 note 002: the sum of $(-1)^{|S|}(q - s)$ over sub-lists $S$ of
total $s < q$. -/
def Kval (v : List ℕ) (q : ℕ) : ℤ :=
  ((v.sublists.filter fun S => S.sum < q).map fun S => (-1 : ℤ) ^ S.length * ((q : ℤ) - S.sum)).sum

/-- Nondecreasing lists of at most `L` parts, each in `[mn, 9]`, with total `n`, listed in
lexicographic order. -/
def partsUpTo : ℕ → ℕ → ℕ → List (List ℕ)
  | _, 0, _ => [[]]
  | 0, _ + 1, _ => []
  | L + 1, n + 1, mn =>
    (List.range' mn (10 - mn)).flatMap fun a =>
      if a ≤ n + 1 then (partsUpTo L (n + 1 - a) a).map (a :: ·) else []

/-- The 71 nondecreasing six-tuples in $1, \dots, 9$ with sum $20$, in lexicographic order. -/
def tuples20 : List (List ℕ) := (partsUpTo 6 20 1).filter (·.length == 6)

/-- Every possible mark: each multiset of at most six parts in $1, \dots, 9$ with total at most
$10$, including the empty mark. -/
def marks10 : List (List ℕ) := (List.range 11).flatMap fun k => partsUpTo 6 k 1

/-- The number of position-subsets of `v` whose content is the multiset `μ`:
$\prod_j \binom{\#_j v}{\#_j \mu}$. -/
def markCount (v μ : List ℕ) : ℕ :=
  ((List.range' 1 9).map fun j => Nat.choose (v.count j) (μ.count j)).prod

/-- The signed total of a mark under an exchange vector `w` on `tuples20`. -/
def markTotal (w : List ℤ) (μ : List ℕ) : ℤ :=
  (List.zipWith (fun v x => x * (markCount v μ : ℤ)) tuples20 w).sum

/-- The change of a reading `f` under the exchange vector `w`. -/
def reading (w : List ℤ) (f : List ℕ → ℤ) : ℤ :=
  (List.zipWith (fun v x => x * f v) tuples20 w).sum

/-- Remainder's vector $U$ (letters decoded as letter $-$ `m`). -/
def exchU : List ℤ := [0, 0, -1, 1, 0, 0, 0, 1, -1, -1, 0, 1, 2, 0, -2, -2, 0, 2, -1, 2, 2, -3, 0, 1, 0, -1, 0, 0, 0, -1, 1, -1, -2, 3, 1, 3, -2, -3, 1, -2, 2, -1, -2, 3, 1, 0, -1, 0, 1, 0, -2, 1, 0, 1, 0, -1, -1, -2, 4, 0, -1, 2, -1, -3, 2, 0, -1, 2, -1, 0, 0]
/-- Remainder's vector $V$. -/
def exchV : List ℤ := [0, 0, 0, 0, 0, -1, 1, 0, 1, -1, -1, 1, 0, 1, -1, 0, 0, 0, -2, 4, 0, -2, 0, 1, -2, 1, 0, -2, 2, 1, -1, 0, -1, 1, 0, 2, 0, -2, -1, 0, 1, -1, -1, 4, 1, -4, 1, 1, -2, -1, 3, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
/-- Remainder's vector $W$. -/
def exchW : List ℤ := [-1, 1, 4, -4, 1, -2, 1, -1, -2, 4, 2, -3, -6, 0, 6, 0, 6, -6, 6, -6, -6, 6, 0, 0, -3, 3, -3, 6, -3, 0, 0, 4, 4, -8, 0, -12, 3, 9, -3, 6, -3, 0, 12, -12, 0, 0, 0, 0, -4, 4, 0, 0, -1, -2, 1, 2, 4, 4, -8, 0, 0, -6, 0, 6, 0, 0, 4, -4, 0, -1, 1]

/-- The index set has 71 tuples and there are 124 marks. -/
theorem exchange_sizes :
    tuples20.length = 71 ∧ marks10.length = 124 ∧ exchU.length = 71 ∧ exchV.length = 71 ∧
      exchW.length = 71 := by
  decide +kernel

/-- **$U$ preserves every mark.** It has total mass $0$ (the empty mark) and annihilates every
sub-multiset mark of total at most $10$, counting positions at ties. -/
theorem exchU_marks : marks10.all (fun μ => markTotal exchU μ == 0) = true := by
  decide +kernel

/-- **$V$ preserves every mark.** -/
theorem exchV_marks : marks10.all (fun μ => markTotal exchV μ == 0) = true := by
  decide +kernel

/-- **$W$ preserves every mark.** -/
theorem exchW_marks : marks10.all (fun μ => markTotal exchW μ == 0) = true := by
  decide +kernel

/-- **$U$'s energy changes** are $(-8, 0, 0)$ for
$((K_{10})_+^2, K_{10}^2, (K_{10} - K_5)^2)$. -/
theorem exchU_energy :
    reading exchU (fun v => (max (Kval v 10) 0) ^ 2) = -8 ∧
      reading exchU (fun v => (Kval v 10) ^ 2) = 0 ∧
      reading exchU (fun v => (Kval v 10 - Kval v 5) ^ 2) = 0 := by
  decide +kernel

/-- **$V$'s energy changes** are $(36, 40, 40)$. -/
theorem exchV_energy :
    reading exchV (fun v => (max (Kval v 10) 0) ^ 2) = 36 ∧
      reading exchV (fun v => (Kval v 10) ^ 2) = 40 ∧
      reading exchV (fun v => (Kval v 10 - Kval v 5) ^ 2) = 40 := by
  decide +kernel

/-- **$W$'s energy changes** are $(0, -24, -36)$. The last two columns of $V$ and $W$,
$\begin{pmatrix}40 & 40\\ -24 & -36\end{pmatrix}$, have determinant $-480 \ne 0$. So $V$ and $W$
can restore both totals after any small perturbation of $U$. -/
theorem exchW_energy :
    reading exchW (fun v => (max (Kval v 10) 0) ^ 2) = 0 ∧
      reading exchW (fun v => (Kval v 10) ^ 2) = -24 ∧
      reading exchW (fun v => (Kval v 10 - Kval v 5) ^ 2) = -36 ∧
      (40 : ℤ) * (-36) - 40 * (-24) = -480 := by
  decide +kernel

/-! ### Ink's 28/27 threshold (CB38 lounge 025) -/

/-- Ink's $K_{10}$ row: for the completions $(10-u, 5+u)$ of the short list $(1,1,1,2)$,
$u = 0, \dots, 5$, the ramp $K_{10}$ reads $0, -2, 2, 2, -2, 0$. Also $K_5 = 0$ on both coffee
lists. -/
theorem ink_K10_row :
    (List.range 6).map (fun u => Kval [1, 1, 1, 2, 10 - u, 5 + u] 10) = [0, -2, 2, 2, -2, 0] ∧
      Kval [1, 1, 1, 2, 6, 9] 5 = 0 ∧ Kval [1, 1, 1, 2, 7, 8] 5 = 0 := by
  decide +kernel

/-- Ink's threshold. The cycle-index weights are $z = 3!\cdot2\cdot6\cdot9 = 648$ and
$3!\cdot2\cdot7\cdot8 = 672$. The combined $K_{10}$ contribution
$-2h_{69}/648 + 2h_{78}/672$ is positive exactly when $27h_{78} > 28h_{69}$. -/
theorem ink_threshold (h69 h78 : ℚ) :
    (Nat.factorial 3 * 2 * 6 * 9 = 648 ∧ Nat.factorial 3 * 2 * 7 * 8 = 672) ∧
      (0 < -2 * h69 / 648 + 2 * h78 / 672 ↔ 28 * h69 < 27 * h78) := by
  refine ⟨by decide, ?_⟩
  constructor <;> intro h <;> linarith

/-! ### Note 001: the first free label reverses the sign -/

/-- Note 001's midpoint rows, checked for $8 \le m \le 12$. With short list $1111$ and completions
$(m-u, m-4+u)$, $K_m$ runs $0,-2,4,-2,0$. With short list $1112$ and completions
$(m-u, m-5+u)$, it runs $0,-2,2,2,-2,0$. -/
theorem first_label_rows :
    (List.range' 8 5).all (fun m =>
      (List.range 5).map (fun u => Kval [1, 1, 1, 1, m - u, m - 4 + u] m) == [0, -2, 4, -2, 0] &&
      (List.range 6).map (fun u => Kval [1, 1, 1, 2, m - u, m - 5 + u] m) ==
        [0, -2, 2, 2, -2, 0]) = true := by
  decide +kernel

/-- Note 001's centre-versus-neighbour comparisons, for all real $m \ge 8$:
$6/(m-2)^2 > 4/((m-1)(m-3))$ (equivalently $m^2 - 4m + 1 > 0$) and
$4/((m-2)(m-3)) > 3/((m-1)(m-4))$ (equivalently $m^2 - 5m - 2 > 0$). -/
theorem first_label_compare (m : ℝ) (hm : 8 ≤ m) :
    4 / ((m - 1) * (m - 3)) < 6 / (m - 2) ^ 2 ∧
      3 / ((m - 1) * (m - 4)) < 4 / ((m - 2) * (m - 3)) := by
  have h1 : 0 < (m - 1) * (m - 3) := by nlinarith
  have h2 : 0 < (m - 2) ^ 2 := by nlinarith
  have h3 : 0 < (m - 1) * (m - 4) := by nlinarith
  have h4 : 0 < (m - 2) * (m - 3) := by nlinarith
  constructor
  · rw [div_lt_div_iff₀ h1 h2]; nlinarith
  · rw [div_lt_div_iff₀ h3 h4]; nlinarith

/-! ### Note 003: every step can rise -/

/-- Nondecreasing lists of at most `L` positive parts, each at least `mn`, with total `n`. -/
def partsAny : ℕ → ℕ → ℕ → List (List ℕ)
  | _, 0, _ => [[]]
  | 0, _ + 1, _ => []
  | L + 1, n + 1, mn =>
    (List.range' mn (n + 2 - mn)).flatMap fun a =>
      if a ≤ n + 1 then (partsAny L (n + 1 - a) a).map (a :: ·) else []

/-- Note 003's split algebra: $D(u) = (m-s+u)(m-u) = m(m-s) + u(s-u)$, so $\Delta^2 D = -2$, and
$D(u) \le D^* = m(m-s) + s^2/4$. -/
theorem rises_D (m s u : ℚ) :
    (m - s + u) * (m - u) = m * (m - s) + u * (s - u) ∧
      (m - s + (u + 2)) * (m - (u + 2)) - 2 * ((m - s + (u + 1)) * (m - (u + 1))) +
        (m - s + u) * (m - u) = -2 ∧
      (m - s + u) * (m - u) ≤ m * (m - s) + s ^ 2 / 4 := by
  refine ⟨by ring, by ring, ?_⟩
  nlinarith [sq_nonneg (s - 2 * u)]

/-- Note 003's first pooling formula, by enumeration: for every four-part short list $a$ of total
$4 \le s \le 6$ and $m \in \{12, 13\}$,
$\sum_{u=0}^{s} (m-s+u)(m-u)\,K_m(a, m-u, m-s+u) = 4\prod a_i$. This is CB38 025's
$-2\sum_j b_j\Delta^2 w$ with $w = D$. -/
theorem rises_pool :
    [12, 13].all (fun m => (List.range' 4 3).all (fun s =>
      ((partsAny 4 s 1).filter (·.length == 4)).all (fun a =>
        ((List.range (s + 1)).map (fun u =>
          ((m - s + u : ℕ) : ℤ) * ((m - u : ℕ) : ℤ) * Kval (a ++ [m - u, m - s + u]) m)).sum ==
          4 * (a.prod : ℤ)))) = true := by
  decide +kernel

/-- Note 003's second pooling formula, in integer form: over four-part short lists of total $s$,
$\sum 24/\prod(\text{multiplicity})! = \binom{s-1}{3}$. Equivalently
$\sum 4\prod a_i/z_a = \binom{s-1}{3}/6$. Checked for $4 \le s \le 30$. -/
theorem rises_shapes :
    (List.range' 4 27).all (fun s =>
      (((partsAny 4 s 1).filter (·.length == 4)).map (fun a =>
        24 / ((a.dedup.map fun j => (a.count j).factorial).prod))).sum ==
        Nat.choose (s - 1) 3) = true := by
  decide +kernel

/-! ### Note 006: reset then restore -/

/-- Note 006's coin is a probability in $[0, 1/2]$. If $\theta \le h_* \le 2\theta$,
$0 \le 1 - U_6 \le \theta/8$ and $b_e b_f \ge \theta > 0$, then
$0 \le (h_* - 2(1 - U_6))/(4 b_e b_f) \le 1/2$. -/
theorem reset_coin (θ h U B : ℝ) (hθ : 0 < θ) (hh1 : θ ≤ h) (hh2 : h ≤ 2 * θ)
    (hU0 : 0 ≤ 1 - U) (hU : 1 - U ≤ θ / 8) (hB : θ ≤ B) :
    0 ≤ (h - 2 * (1 - U)) / (4 * B) ∧ (h - 2 * (1 - U)) / (4 * B) ≤ 1 / 2 := by
  have hB0 : 0 < 4 * B := by linarith
  constructor
  · exact div_nonneg (by linarith) hB0.le
  · rw [div_le_iff₀ hB0]; linarith

/-- Note 006's factorial margin: $16\log 16 < 45$, via $\log 2 < 0.6931471808$. -/
theorem reset_log : 16 * Real.log 16 < 45 := by
  have h : Real.log 16 = 4 * Real.log 2 := by
    rw [show (16 : ℝ) = 2 ^ 4 by norm_num, Real.log_pow]; norm_num
  rw [h]
  have := Real.log_two_lt_d9
  linarith

/-! ### Note 008: the deficit statistic $T$ -/

/-- Note 008's statistic $T = K_m + 2(K_1 + \cdots + K_{m-1})$. -/
def Tstat (v : List ℕ) (m : ℕ) : ℤ :=
  Kval v m + 2 * ((List.range' 1 (m - 1)).map fun u => Kval v u).sum

/-- **Note 008's scribe line, finite instance $m = 10$.** For every partition of $20$ into four or
six parts, each at most $9$, $T = K_{10} + 2\sum_{u<10} K_u = 0$. Even fully readable lists are
invisible to $T$. -/
theorem deficit_even_zero :
    ((partsUpTo 6 20 1).filter (fun v => v.length == 4 || v.length == 6)).all
      (fun v => Tstat v 10 == 0) = true := by
  decide +kernel

/-- Note 008's three-cycle value at $m = 10$: on every fully readable three-cycle list,
$T = m^2 - \sum (m - a_i)^2 > 0$. -/
theorem deficit_three :
    ((partsUpTo 3 20 1).filter (·.length == 3)).all (fun v =>
      Tstat v 10 == 100 - (v.map fun a => ((10 : ℤ) - a) ^ 2).sum &&
        decide (0 < Tstat v 10)) = true := by
  decide +kernel

/-- Note 008's peeling identity at $m = 10$: on every four-part full list, removing any cycle $c$
gives $K_{10}(v) = -2K_{10-|c|}(v \setminus c)$. -/
theorem deficit_peel :
    ((partsUpTo 4 20 1).filter (·.length == 4)).all (fun v =>
      v.all (fun c => Kval v 10 == -2 * Kval (v.erase c) (10 - c))) = true := by
  decide +kernel

/-! ### Note 010: the tower and the box spline -/

/-- Note 010's tower statistic $M_k(v) = \sum (-1)^{\#}(m - t)^k$ over sub-lists of total $t < m$. -/
def Mtower (v : List ℕ) (m k : ℕ) : ℤ :=
  ((v.sublists.filter fun S => S.sum < m).map fun S =>
    (-1 : ℤ) ^ S.length * ((m : ℤ) - S.sum) ^ k).sum

/-- **Note 010's first scribe line, finite instance $m = 10$.** For a partition of $20$ into $r$
parts, each at most $9$, and $k \equiv r \pmod 2$ with $k \le r$: $M_k = 0$ if $k < r$ and
$M_k = k!\prod a_i/2$ if $k = r$. Checked for $r = 4$ ($k = 2, 4$), $r = 5$ ($k = 1, 3, 5$) and
$r = 6$ ($k = 2, 4, 6$). -/
theorem tower_parity :
    [(4, [2, 4]), (5, [1, 3, 5]), (6, [2, 4, 6])].all (fun rk =>
      ((partsUpTo 6 20 1).filter (·.length == rk.1)).all (fun v =>
        rk.2.all (fun k =>
          Mtower v 10 k == if k < rk.1 then 0 else (k.factorial * v.prod : ℤ) / 2))) = true := by
  decide +kernel

/-- Note 010's trapezoid $Tr(y) = \max(0, \min(y, c, d, c+d-y))$. -/
def trap (c d y : ℤ) : ℤ := max 0 (min (min y c) (min d (c + d - y)))

/-- **Note 010's second scribe line, finite instance $m = 10$.** For every four-part partition
$a \le b \le c \le d$ of $20$ with parts at most $9$,
$K_{10} = Tr(10) - Tr(10-a) - Tr(10-b) + Tr(10-a-b) = -2\min(a, 10-d) \le 0$. -/
theorem trapezoid_K :
    ((partsUpTo 4 20 1).filter (·.length == 4)).all (fun v =>
      let a : ℤ := v[0]!; let b : ℤ := v[1]!; let c : ℤ := v[2]!; let d : ℤ := v[3]!
      Kval v 10 == trap c d 10 - trap c d (10 - a) - trap c d (10 - b) + trap c d (10 - a - b) &&
        Kval v 10 == -2 * min a (10 - d) && decide (Kval v 10 ≤ 0)) = true := by
  decide +kernel

end Conf2Round39Island1
