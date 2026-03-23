/-
  GCD.lean — GCD necessary condition for Subset Sum

  A basic but important fact: if gcd(a₁,...,aₙ) = g, then any
  achievable subset sum must be divisible by g. This is a necessary
  (but not sufficient) condition for solvability.

  Over ℤ, this is the simplest "obstruction" to Subset Sum:
  if g ∤ t, then no subset of {a₁,...,aₙ} sums to t.

  This connects to:
  - Number theory (divisibility, GCD)
  - Smith Normal Form (the 1-dimensional case)
  - Chinese Remainder Theorem (decomposing the problem by primes)
-/

import Mathlib.Data.Finset.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Int.GCD
import Mathlib.Data.ZMod.Basic
import Zpnenp2.SubsetSum

open Finset

/-! ## Every subset sum is divisible by the GCD -/

/-- The GCD of a finset of integers. -/
def finsetGcd (s : Finset ℤ) : ℕ :=
  s.fold Nat.gcd 0 (fun x => x.natAbs)

/-- Any single element is divisible by the GCD of the set. -/
theorem dvd_of_mem_finsetGcd {s : Finset ℤ} {a : ℤ} (ha : a ∈ s) :
    (finsetGcd s : ℤ) ∣ a := by
  sorry -- requires fold_induction on gcd

/-- The sum of a subset is divisible by the GCD of the parent set.

    If gcd(a₁,...,aₙ) = g, then for any I ⊆ {1,...,n}:
    g | Σᵢ∈I aᵢ

    Proof: each aᵢ is divisible by g, so their sum is too. -/
theorem gcd_dvd_subsetSum {s : Finset ℤ} {s' : Finset ℤ} (hs' : s' ⊆ s) :
    (finsetGcd s : ℤ) ∣ s'.sum id := by
  sorry -- follows from dvd_of_mem_finsetGcd + dvd_sum

/-- **GCD necessary condition**: if SubsetSum s t, then gcd(s) | t.

    This is the most basic obstruction. If t is not divisible by the
    GCD of all elements, then no subset can sum to t.

    Example: s = {6, 10, 15}, gcd = 1, so every target is possible.
    Example: s = {6, 10, 14}, gcd = 2, so odd targets are impossible. -/
theorem gcd_dvd_of_subsetSum {s : Finset ℤ} {t : ℤ} (h : SubsetSum s t) :
    (finsetGcd s : ℤ) ∣ t := by
  obtain ⟨s', hs'mem, hs'sum⟩ := h
  rw [← hs'sum]
  exact gcd_dvd_subsetSum (mem_powerset.mp hs'mem)

/-- Contrapositive: if gcd(s) ∤ t, then Subset Sum has no solution.

    This gives a polynomial-time certificate for NO instances
    (when the GCD obstruction applies). -/
theorem not_subsetSum_of_not_dvd {s : Finset ℤ} {t : ℤ}
    (h : ¬ (finsetGcd s : ℤ) ∣ t) : ¬ SubsetSum s t :=
  fun hsol => h (gcd_dvd_of_subsetSum hsol)

/-! ## Modular necessary conditions

Beyond GCD, we can check modular conditions: for each prime p
dividing some element, reduce mod p and check solvability.

This is the "local-to-global" perspective from algebraic number theory:
- Local (mod p): easy to check (linear algebra over 𝔽ₚ)
- Global (over ℤ): NP-hard

The gap between local and global solvability is where NP-hardness lives. -/

/-- Subset Sum mod m: if SubsetSum s t over ℤ, then SubsetSum (s mod m) (t mod m)
    over ℤ/mℤ. Reduction modulo m preserves solvability. -/
theorem subsetSum_mod {s : Finset ℤ} {t : ℤ} {m : ℕ} (hm : 0 < m)
    (h : SubsetSum s t) :
    SubsetSum (s.image (Int.cast : ℤ → ZMod m)) (Int.cast t : ZMod m) := by
  sorry

/-- Contrapositive: if Subset Sum mod m has no solution, then the
    original problem over ℤ has no solution either. -/
theorem not_subsetSum_of_not_mod {s : Finset ℤ} {t : ℤ} {m : ℕ} (hm : 0 < m)
    (h : ¬ SubsetSum (s.image (Int.cast : ℤ → ZMod m)) (Int.cast t : ZMod m)) :
    ¬ SubsetSum s t := by
  sorry

/-! ## Counting mod p: Chevalley-Warning perspective

Over 𝔽ₚ, the number of solutions to Subset Sum (viewed as a polynomial
system x² = x for Booleanity, Σaᵢxᵢ = t for the sum) satisfies:

  #solutions ≡ 0 (mod p)   when n ≥ 2

by Chevalley-Warning (total degree 2n + 1 < n + 1 variables... wait,
we have n variables and degree 2n, which exceeds n, so CW doesn't
apply directly). Actually CW requires degree sum < number of variables.
For Subset Sum: each xᵢ² - xᵢ has degree 2, and Σaᵢxᵢ - t has degree 1.
Total degree = 2n + 1, number of variables = n.
CW applies when 2n + 1 < n, which is never true for n ≥ 2.

So Chevalley-Warning does NOT directly help for Subset Sum.
This is an important negative observation to formalize. -/

/-- The Chevalley-Warning degree condition fails for Subset Sum:
    the system has n variables but total degree 2n + 1 > n.
    Therefore CW gives no information about the number of solutions. -/
theorem chevalley_warning_fails_for_subsetSum (n : ℕ) (hn : 2 ≤ n) :
    ¬ (2 * n + 1 < n) := by omega
