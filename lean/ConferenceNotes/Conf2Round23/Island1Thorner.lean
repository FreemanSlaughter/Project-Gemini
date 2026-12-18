import Mathlib

namespace Conf2Round23Island1QuorumThorner

/-- Rime's 50-tuple `thorner_thm15_x0_49_rk1` from room note 025 (`r23_rime_thorner_50tuples.json`): strictly increasing, residues mod `28` in `[3, 19, 27]`, coprime to `28`,
diameter `948`, and a missed residue class modulo every prime up to 47. -/
theorem thorner_thorner_thm15_x0_49_rk1 :
    let T : List ℕ := [3, 27, 55, 87, 103, 111, 115, 171, 187, 195, 223, 243, 255, 271, 307, 327, 355, 363, 367, 391, 411, 423, 447, 451, 475, 495, 507, 523, 531, 535, 591, 607, 615, 643, 663, 675, 703, 727, 747, 775, 783, 787, 811, 831, 843, 871, 915, 927, 943, 951]
    T.length = 50 ∧ T.Pairwise (· < ·) ∧
    (∀ x ∈ T, x % 28 ∈ ([3, 19, 27] : List ℕ)) ∧ (∀ x ∈ T, Nat.gcd x 28 = 1) ∧
    T.getLast? = some 951 ∧ T.head? = some 3 ∧ 951 - 3 = 948 ∧
    (∀ p ∈ ([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47] : List ℕ), ∃ r ∈ List.range p, ∀ x ∈ T, x % p ≠ r) := by
  decide +kernel

/-- Rime's 50-tuple `thorner_thm16_congruent_rk1` from room note 025 (`r23_rime_thorner_50tuples.json`): strictly increasing, residues mod `8` in `[5, 7]`, coprime to `8`,
diameter `470`, and a missed residue class modulo every prime up to 47. -/
theorem thorner_thorner_thm16_congruent_rk1 :
    let T : List ℕ := [7, 13, 21, 37, 61, 63, 69, 79, 87, 93, 111, 117, 127, 133, 157, 159, 183, 189, 199, 213, 223, 231, 237, 247, 253, 261, 271, 279, 301, 303, 309, 327, 343, 349, 351, 357, 367, 373, 381, 391, 397, 399, 421, 423, 429, 439, 453, 463, 469, 477]
    T.length = 50 ∧ T.Pairwise (· < ·) ∧
    (∀ x ∈ T, x % 8 ∈ ([5, 7] : List ℕ)) ∧ (∀ x ∈ T, Nat.gcd x 8 = 1) ∧
    T.getLast? = some 477 ∧ T.head? = some 7 ∧ 477 - 7 = 470 ∧
    (∀ p ∈ ([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47] : List ℕ), ∃ r ∈ List.range p, ∀ x ∈ T, x % p ≠ r) := by
  decide +kernel

/-- Rime's 50-tuple `thorner_thm16_noncongruent_rk0` from room note 025 (`r23_rime_thorner_50tuples.json`): strictly increasing, residues mod `8` in `[3]`, coprime to `8`,
diameter `984`, and a missed residue class modulo every prime up to 47. -/
theorem thorner_thorner_thm16_noncongruent_rk0 :
    let T : List ℕ := [3, 19, 27, 67, 123, 139, 147, 187, 195, 235, 243, 259, 283, 315, 339, 355, 363, 379, 403, 427, 435, 459, 475, 507, 523, 547, 579, 595, 603, 627, 643, 675, 699, 715, 739, 763, 787, 795, 819, 843, 859, 867, 883, 907, 915, 939, 955, 963, 979, 987]
    T.length = 50 ∧ T.Pairwise (· < ·) ∧
    (∀ x ∈ T, x % 8 ∈ ([3] : List ℕ)) ∧ (∀ x ∈ T, Nat.gcd x 8 = 1) ∧
    T.getLast? = some 987 ∧ T.head? = some 3 ∧ 987 - 3 = 984 ∧
    (∀ p ∈ ([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47] : List ℕ), ∃ r ∈ List.range p, ∀ x ∈ T, x % p ≠ r) := by
  decide +kernel

/-- Rime's 50-tuple `thorner_p3_e2p_rk1` from room note 025 (`r23_rime_thorner_50tuples.json`): strictly increasing, residues mod `4` in `[3]`, coprime to `4`,
diameter `492`, and a missed residue class modulo every prime up to 47. -/
theorem thorner_thorner_p3_e2p_rk1 :
    let T : List ℕ := [3, 11, 15, 35, 63, 71, 75, 95, 99, 119, 123, 131, 143, 159, 171, 179, 183, 191, 203, 215, 219, 231, 239, 255, 263, 275, 291, 299, 303, 315, 323, 339, 351, 359, 371, 383, 395, 399, 411, 423, 431, 435, 443, 455, 459, 471, 479, 483, 491, 495]
    T.length = 50 ∧ T.Pairwise (· < ·) ∧
    (∀ x ∈ T, x % 4 ∈ ([3] : List ℕ)) ∧ (∀ x ∈ T, Nat.gcd x 4 = 1) ∧
    T.getLast? = some 495 ∧ T.head? = some 3 ∧ 495 - 3 = 492 ∧
    (∀ p ∈ ([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47] : List ℕ), ∃ r ∈ List.range p, ∀ x ∈ T, x % p ≠ r) := by
  decide +kernel

/-- Rime's 50-tuple `thorner_p3_e2p_rk0` from room note 025 (`r23_rime_thorner_50tuples.json`): strictly increasing, residues mod `8` in `[5]`, coprime to `8`,
diameter `984`, and a missed residue class modulo every prime up to 47. -/
theorem thorner_thorner_p3_e2p_rk0 :
    let T : List ℕ := [5, 13, 29, 37, 53, 77, 85, 109, 125, 133, 149, 173, 197, 205, 229, 253, 277, 293, 317, 349, 365, 389, 397, 413, 445, 469, 485, 517, 533, 557, 565, 589, 613, 629, 637, 653, 725, 733, 749, 757, 797, 805, 845, 853, 869, 877, 925, 965, 973, 989]
    T.length = 50 ∧ T.Pairwise (· < ·) ∧
    (∀ x ∈ T, x % 8 ∈ ([5] : List ℕ)) ∧ (∀ x ∈ T, Nat.gcd x 8 = 1) ∧
    T.getLast? = some 989 ∧ T.head? = some 5 ∧ 989 - 5 = 984 ∧
    (∀ p ∈ ([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47] : List ℕ), ∃ r ∈ List.range p, ∀ x ∈ T, x % p ≠ r) := by
  decide +kernel

/-- Rime's 50-tuple `qf_x2_plus_y2` from room note 025 (`r23_rime_thorner_50tuples.json`): strictly increasing, residues mod `4` in `[1]`, coprime to `4`,
diameter `492`, and a missed residue class modulo every prime up to 47. -/
theorem thorner_qf_x2_plus_y2 :
    let T : List ℕ := [1, 9, 13, 21, 33, 37, 49, 57, 69, 73, 121, 129, 133, 141, 153, 157, 169, 177, 181, 189, 201, 213, 217, 229, 241, 253, 261, 273, 289, 297, 309, 313, 321, 337, 349, 357, 373, 381, 393, 397, 409, 429, 433, 441, 453, 469, 477, 481, 489, 493]
    T.length = 50 ∧ T.Pairwise (· < ·) ∧
    (∀ x ∈ T, x % 4 ∈ ([1] : List ℕ)) ∧ (∀ x ∈ T, Nat.gcd x 4 = 1) ∧
    T.getLast? = some 493 ∧ T.head? = some 1 ∧ 493 - 1 = 492 ∧
    (∀ p ∈ ([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47] : List ℕ), ∃ r ∈ List.range p, ∀ x ∈ T, x % p ≠ r) := by
  decide +kernel

/-- Rime's 50-tuple `qf_x2_plus_2y2` from room note 025 (`r23_rime_thorner_50tuples.json`): strictly increasing, residues mod `8` in `[1, 3]`, coprime to `8`,
diameter `470`, and a missed residue class modulo every prime up to 47. -/
theorem thorner_qf_x2_plus_2y2 :
    let T : List ℕ := [3, 11, 33, 35, 41, 51, 59, 65, 75, 81, 83, 89, 105, 123, 129, 131, 153, 161, 171, 179, 185, 195, 201, 209, 219, 233, 243, 249, 251, 273, 275, 299, 305, 315, 321, 329, 339, 345, 353, 363, 369, 371, 395, 419, 425, 441, 443, 459, 465, 473]
    T.length = 50 ∧ T.Pairwise (· < ·) ∧
    (∀ x ∈ T, x % 8 ∈ ([1, 3] : List ℕ)) ∧ (∀ x ∈ T, Nat.gcd x 8 = 1) ∧
    T.getLast? = some 473 ∧ T.head? = some 3 ∧ 473 - 3 = 470 ∧
    (∀ p ∈ ([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47] : List ℕ), ∃ r ∈ List.range p, ∀ x ∈ T, x % p ≠ r) := by
  decide +kernel

/-- Rime's 50-tuple `qf_x2_plus_3y2` from room note 025 (`r23_rime_thorner_50tuples.json`): strictly increasing, residues mod `3` in `[1]`, coprime to `3`,
diameter `510`, and a missed residue class modulo every prime up to 47. -/
theorem thorner_qf_x2_plus_3y2 :
    let T : List ℕ := [1, 7, 13, 19, 31, 37, 43, 73, 79, 91, 97, 103, 121, 133, 139, 157, 163, 169, 181, 187, 199, 211, 217, 223, 229, 241, 247, 271, 301, 307, 313, 331, 337, 343, 349, 367, 373, 379, 397, 409, 421, 427, 433, 451, 463, 469, 481, 493, 499, 511]
    T.length = 50 ∧ T.Pairwise (· < ·) ∧
    (∀ x ∈ T, x % 3 ∈ ([1] : List ℕ)) ∧ (∀ x ∈ T, Nat.gcd x 3 = 1) ∧
    T.getLast? = some 511 ∧ T.head? = some 1 ∧ 511 - 1 = 510 ∧
    (∀ p ∈ ([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47] : List ℕ), ∃ r ∈ List.range p, ∀ x ∈ T, x % p ≠ r) := by
  decide +kernel

/-- Rime's 50-tuple `qf_x2_plus_5y2` from room note 025 (`r23_rime_thorner_50tuples.json`): strictly increasing, residues mod `20` in `[1, 9]`, coprime to `20`,
diameter `980`, and a missed residue class modulo every prime up to 47. -/
theorem thorner_qf_x2_plus_5y2 :
    let T : List ℕ := [1, 9, 21, 49, 61, 81, 121, 129, 141, 169, 189, 201, 229, 241, 289, 309, 361, 369, 409, 421, 429, 441, 481, 501, 529, 541, 549, 589, 609, 621, 649, 661, 681, 709, 721, 729, 781, 789, 801, 829, 841, 849, 861, 889, 901, 921, 949, 961, 969, 981]
    T.length = 50 ∧ T.Pairwise (· < ·) ∧
    (∀ x ∈ T, x % 20 ∈ ([1, 9] : List ℕ)) ∧ (∀ x ∈ T, Nat.gcd x 20 = 1) ∧
    T.getLast? = some 981 ∧ T.head? = some 1 ∧ 981 - 1 = 980 ∧
    (∀ p ∈ ([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47] : List ℕ), ∃ r ∈ List.range p, ∀ x ∈ T, x % p ≠ r) := by
  decide +kernel

/-- Rime's 50-tuple `qf_x2_plus_7y2` from room note 025 (`r23_rime_thorner_50tuples.json`): strictly increasing, residues mod `7` in `[1, 2, 4]`, coprime to `7`,
diameter `474`, and a missed residue class modulo every prime up to 47. -/
theorem thorner_qf_x2_plus_7y2 :
    let T : List ℕ := [4, 8, 16, 22, 44, 58, 64, 74, 86, 88, 92, 106, 116, 128, 142, 148, 158, 172, 176, 184, 212, 214, 218, 226, 232, 242, 254, 256, 268, 274, 284, 296, 298, 302, 316, 326, 344, 352, 358, 368, 382, 386, 394, 422, 424, 428, 436, 452, 466, 478]
    T.length = 50 ∧ T.Pairwise (· < ·) ∧
    (∀ x ∈ T, x % 7 ∈ ([1, 2, 4] : List ℕ)) ∧ (∀ x ∈ T, Nat.gcd x 7 = 1) ∧
    T.getLast? = some 478 ∧ T.head? = some 4 ∧ 478 - 4 = 474 ∧
    (∀ p ∈ ([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47] : List ℕ), ∃ r ∈ List.range p, ∀ x ∈ T, x % p ≠ r) := by
  decide +kernel

end Conf2Round23Island1QuorumThorner
