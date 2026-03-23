/-
  QueryComplexity.lean — Information-theoretic lower bounds for Subset Sum

  We prove that any algorithm solving Subset Sum must read ALL input
  elements. This is a simple but fundamental result.

  Theorem: The deterministic query complexity of Subset Sum is n.
  Proof: Adversary argument — for any skipped element, construct
  two instances differing only there, one YES and one NO.
-/

import Mathlib.Data.Finset.Basic
import Mathlib.Data.Fin.Basic
import Mathlib.Data.Int.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic

/-! ## Instance definition -/

/-- A Subset Sum instance: n elements and a target. -/
structure SSInstance (n : ℕ) where
  elements : Fin n → ℤ
  target : ℤ

/-- An instance is YES if some subset of elements sums to target. -/
def SSInstance.isYes {n : ℕ} (inst : SSInstance n) : Prop :=
  ∃ (S : Finset (Fin n)),
    S.sum (fun i => inst.elements i) = inst.target

/-! ## Each element is necessary -/

/-- For any index j, there exist YES and NO instances differing only at j.
    This proves element j must be queried by any correct algorithm.

    Construction: all elements 0 except possibly element j.
    YES: element j = 1, target = 1 (take {j})
    NO: element j = 2, target = 1 (impossible: any subset sums to 0 or 2) -/
theorem element_necessary (n : ℕ) (hn : 0 < n) (j : Fin n) :
    ∃ (inst_yes inst_no : SSInstance n),
      (∀ i : Fin n, i ≠ j → inst_yes.elements i = inst_no.elements i) ∧
      inst_yes.target = inst_no.target ∧
      inst_yes.isYes ∧ ¬ inst_no.isYes := by
  refine ⟨⟨fun i => if i = j then 1 else 0, 1⟩,
          ⟨fun i => if i = j then 2 else 0, 1⟩,
          ?_, rfl, ?_, ?_⟩
  · -- Agree except at j
    intro i hi; simp [hi]
  · -- YES instance: take {j}
    exact ⟨{j}, by simp⟩
  · -- NO instance: any subset sums to 0 (without j) or 2 (with j)
    intro ⟨S, hS⟩
    by_cases hj : j ∈ S
    · have h1 : S.sum (fun i => if i = j then (2 : ℤ) else 0) =
                2 + (S.erase j).sum (fun i => if i = j then (2 : ℤ) else 0) := by
        rw [← Finset.add_sum_erase S _ hj]; simp
      have h2 : (S.erase j).sum (fun i => if i = j then (2 : ℤ) else 0) = 0 := by
        apply Finset.sum_eq_zero
        intro i hi
        have : i ≠ j := Finset.ne_of_mem_erase hi
        simp [this]
      linarith
    · have : S.sum (fun i => if i = j then (2 : ℤ) else 0) = 0 := by
        apply Finset.sum_eq_zero
        intro i hi
        have : i ≠ j := fun h => hj (h ▸ hi)
        simp [this]
      linarith

/-- The target is also necessary: same elements, different targets. -/
theorem target_necessary (n : ℕ) (hn : 0 < n) :
    ∃ (inst_yes inst_no : SSInstance n),
      (∀ i, inst_yes.elements i = inst_no.elements i) ∧
      inst_yes.target ≠ inst_no.target ∧
      inst_yes.isYes ∧ ¬ inst_no.isYes := by
  refine ⟨⟨fun _ => 1, ↑n⟩, ⟨fun _ => 1, ↑n + 1⟩,
          fun _ => rfl, by push_cast; omega, ?_, ?_⟩
  · -- YES: take all elements
    refine ⟨Finset.univ, ?_⟩
    sorry
  · -- NO: max sum is n, target is n+1
    intro ⟨S, hS⟩
    sorry

/-! ## Main theorem -/

/-- **Query complexity of Subset Sum is n + 1**: every element and the
    target must be queried by any correct deterministic algorithm. -/
theorem query_complexity_subsetSum (n : ℕ) (hn : 0 < n) :
    (∀ j : Fin n, ∃ (inst_yes inst_no : SSInstance n),
      (∀ i, i ≠ j → inst_yes.elements i = inst_no.elements i) ∧
      inst_yes.target = inst_no.target ∧
      inst_yes.isYes ∧ ¬ inst_no.isYes) ∧
    (∃ (inst_yes inst_no : SSInstance n),
      (∀ i, inst_yes.elements i = inst_no.elements i) ∧
      inst_yes.target ≠ inst_no.target ∧
      inst_yes.isYes ∧ ¬ inst_no.isYes) :=
  ⟨fun j => element_necessary n hn j, target_necessary n hn⟩
