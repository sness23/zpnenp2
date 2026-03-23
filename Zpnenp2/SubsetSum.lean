/-
  SubsetSum.lean — Core definitions (mirrored from zpnenp for self-containment)

  We define Subset Sum over arbitrary additive commutative monoids,
  not just ℤ. This generality lets us instantiate the same framework
  over ℤ, ℤ/nℤ, ℤ/pℤ, ℝ, or any ring.
-/

import Mathlib.Data.Finset.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

open Finset

/-! ## General Subset Sum -/

/-- `SubsetSum s t`: there exists a subset of `s` whose sum equals `t`. -/
def SubsetSum {M : Type*} [AddCommMonoid M] (s : Finset M) (t : M) : Prop :=
  ∃ s' ∈ s.powerset, s'.sum id = t

/-- The set of all achievable subset sums. -/
def subsetSums {M : Type*} [AddCommMonoid M] [DecidableEq M] (s : Finset M) : Finset M :=
  s.powerset.image (fun s' => s'.sum id)

/-- `t` is an achievable subset sum iff `SubsetSum s t`. -/
theorem mem_subsetSums {M : Type*} [AddCommMonoid M] [DecidableEq M]
    {s : Finset M} {t : M} :
    t ∈ subsetSums s ↔ SubsetSum s t := by
  simp [subsetSums, SubsetSum, mem_image]

/-- The empty subset always sums to 0. -/
theorem subsetSum_zero {M : Type*} [AddCommMonoid M] (s : Finset M) :
    SubsetSum s 0 :=
  ⟨∅, mem_powerset.mpr (empty_subset s), sum_empty⟩

/-- SubsetSum is decidable for finite sets. -/
instance SubsetSum.decidable {M : Type*} [AddCommMonoid M] [DecidableEq M]
    (s : Finset M) (t : M) : Decidable (SubsetSum s t) := by
  rw [show SubsetSum s t ↔ t ∈ subsetSums s from mem_subsetSums.symm]
  exact inferInstance

/-- Subset sums are monotone in the input set. -/
theorem subsetSum_mono {M : Type*} [AddCommMonoid M]
    {s t : Finset M} (h : s ⊆ t) {target : M}
    (hs : SubsetSum s target) : SubsetSum t target := by
  obtain ⟨s', hs'mem, hs'sum⟩ := hs
  exact ⟨s', mem_powerset.mpr ((mem_powerset.mp hs'mem).trans h), hs'sum⟩

/-- Number of achievable subset sums is at most 2^|s|. -/
theorem card_subsetSums_le {M : Type*} [AddCommMonoid M] [DecidableEq M]
    (s : Finset M) : #(subsetSums s) ≤ 2 ^ #s :=
  calc #(subsetSums s) ≤ #s.powerset := card_image_le
    _ = 2 ^ #s := card_powerset s

/-- The total sum is always achievable. -/
theorem sum_mem_subsetSums {M : Type*} [AddCommMonoid M] [DecidableEq M]
    (s : Finset M) : s.sum id ∈ subsetSums s := by
  rw [mem_subsetSums]
  exact ⟨s, mem_powerset.mpr (Finset.Subset.refl s), rfl⟩

/-- Each element is achievable (as a singleton subset). -/
theorem mem_of_mem_subsetSums {M : Type*} [AddCommMonoid M] [DecidableEq M]
    {s : Finset M} {a : M} (ha : a ∈ s) : a ∈ subsetSums s := by
  rw [mem_subsetSums]
  exact ⟨{a}, mem_powerset.mpr (singleton_subset_iff.mpr ha), by simp⟩

/-! ## Solution counting -/

/-- The number of subsets of `s` that sum to `t`. -/
def numSubsetSums {M : Type*} [AddCommMonoid M] [DecidableEq M]
    (s : Finset M) (t : M) : ℕ :=
  (s.powerset.filter (fun s' => s'.sum id = t)).card

/-- Total solutions across all targets equals 2^|s|. -/
theorem sum_numSubsetSums {M : Type*} [AddCommMonoid M] [DecidableEq M]
    (s : Finset M) : (subsetSums s).sum (numSubsetSums s) = 2 ^ #s := by
  sorry -- requires partitioning powerset by sum value

/-- SubsetSum s t ↔ numSubsetSums s t > 0. -/
theorem subsetSum_iff_numSubsetSums_pos {M : Type*} [AddCommMonoid M] [DecidableEq M]
    (s : Finset M) (t : M) : SubsetSum s t ↔ 0 < numSubsetSums s t := by
  sorry
