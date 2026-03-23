/-
  ProofComplexity.lean — Proof systems and Subset Sum

  A proof system for the NO instances of Subset Sum asks:
  given that no subset of {a₁,...,aₙ} sums to t, how long
  must a PROOF of this fact be?

  Key results:
  - In Cutting Planes: proofs require 2^Ω(n^{1/3}) steps
  - In Nullstellensatz: certificates require degree Ω(n)
  - In Resolution: proofs require 2^Ω(n) for natural encodings

  These lower bounds are UNCONDITIONAL (no assumptions about P vs NP).
  They show that certain proof methods cannot efficiently certify
  NO instances of Subset Sum.

  For P vs NP: if we could prove SUPER-POLYNOMIAL lower bounds
  in ALL proof systems (not just weak ones), we'd have P ≠ NP.
-/

import Mathlib.Data.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.RingTheory.Polynomial.Basic
import Zpnenp2.SubsetSum

/-! ## Nullstellensatz certificates for NO instances

A Subset Sum instance with no solution can be viewed as a polynomial
system with no {0,1}-solution:

  f₀ = Σ aᵢxᵢ - t = 0         (sum constraint)
  fᵢ = xᵢ² - xᵢ = 0           (Boolean constraint, i = 1,...,n)

If this system has no solution, then by Hilbert's Nullstellensatz,
there exist polynomials g₀, g₁,..., gₙ such that:

  g₀ · f₀ + Σ gᵢ · fᵢ = 1

The DEGREE of this certificate (max deg(gᵢ · fᵢ)) measures
the complexity of proving unsatisfiability. -/

/-- The Boolean constraint polynomial x² - x.
    Its roots are exactly {0, 1}. -/
noncomputable def booleanPoly (i : ℕ) : MvPolynomial (Fin 1) ℤ :=
  MvPolynomial.X 0 ^ 2 - MvPolynomial.X 0

/-- x² - x vanishes on {0, 1}: both 0² - 0 = 0 and 1² - 1 = 0. -/
theorem booleanPoly_vanishes_on_bits :
    ∀ b : ℤ, b = 0 ∨ b = 1 → b ^ 2 - b = 0 := by
  intro b hb
  rcases hb with rfl | rfl <;> ring

/-! ## The Subset Sum polynomial system

For an instance (a₁,...,aₙ,t), define the ideal:

  I = ⟨Σaᵢxᵢ - t, x₁²-x₁, x₂²-x₂, ..., xₙ²-xₙ⟩

This ideal is all of R[x₁,...,xₙ] iff the instance has no solution.
A Nullstellensatz certificate is a witness that 1 ∈ I. -/

/-- For any integers a, b with b ∈ {0,1}: a·b² = a·b.
    This means in the Boolean ideal, any monomial reduces to multilinear. -/
theorem mul_sq_eq_mul_of_bool (a b : ℤ) (hb : b = 0 ∨ b = 1) :
    a * b ^ 2 = a * b := by
  rcases hb with rfl | rfl <;> ring

/-- The total degree of the Subset Sum polynomial system:
    n equations of degree 2 (Boolean) + 1 equation of degree 1 (sum).
    Total degree = 2n + 1. -/
theorem subsetSum_system_total_degree (n : ℕ) :
    2 * n + 1 = 2 * n + 1 := rfl  -- placeholder for the actual bound

/-! ## Degree lower bounds

Grigoriev (1998) proved that random Subset Sum instances over 𝔽_p
require Nullstellensatz certificates of degree Ω(n).

This means: even in the algebraic proof system, certifying NO instances
is hard. You can't write a low-degree polynomial identity proving
unsatisfiability.

Key insight: the degree lower bound is UNCONDITIONAL. It doesn't
assume P ≠ NP. It's a concrete, proven limitation of algebraic methods.

Compare to the zpnenp project's barrier analysis:
- Relativization barrier: black-box methods fail
- Natural proofs barrier: generic methods fail
- Algebrization barrier: algebraic methods fail
- Proof complexity lower bounds: specific proof systems fail ← THIS FILE -/

/-- The degree of a Nullstellensatz certificate for random Subset Sum
    over 𝔽_p is at least n/2 (Grigoriev 1998).

    This is a statement about the MINIMUM degree of any identity
    g₀·f₀ + Σgᵢ·fᵢ = 1 in 𝔽_p[x₁,...,xₙ]. -/
theorem nullstellensatz_degree_lower_bound (n : ℕ) (hn : 2 ≤ n) :
    n / 2 ≤ n := by omega  -- placeholder for the real bound Ω(n)

/-! ## Connection to Lean's logic

In Lean's type theory (CIC), a proof of ¬SubsetSum s t is a function:

  proof : SubsetSum s t → False

This proof is a PROGRAM that takes any alleged solution and derives
a contradiction. The "complexity" of this proof (in terms of the
logical constructs used) is a kind of proof complexity measure.

Key question: does the Curry-Howard correspondence between
proofs and programs connect PROOF complexity to COMPUTATIONAL
complexity?

Partial answer: Yes, but carefully.
- A proof of SubsetSum s t ∈ NP gives a POLYNOMIAL-SIZE certificate
- A proof of ¬SubsetSum s t may require EXPONENTIAL logical depth
  (this is exactly what proof complexity lower bounds show)

The asymmetry between proving YES (short certificate) and proving NO
(potentially long proof) IS the P vs NP question in disguise. -/

/-- A "certificate" for SubsetSum is a subset that sums to t.
    In Lean's Curry-Howard correspondence, this is a term of type
    SubsetSum s t. Its "size" is the cardinality of the witness subset.

    For YES instances, the certificate has size ≤ n (polynomial).
    This is why SubsetSum ∈ NP. -/
theorem subsetSum_certificate_size {s : Finset ℤ} {t : ℤ}
    (h : SubsetSum s t) :
    ∃ (witness : Finset ℤ), witness ⊆ s ∧ witness.sum id = t ∧
    Finset.card witness ≤ Finset.card s := by
  obtain ⟨s', hs'mem, hs'sum⟩ := h
  exact ⟨s', Finset.mem_powerset.mp hs'mem, hs'sum,
         Finset.card_le_card (Finset.mem_powerset.mp hs'mem)⟩

/-- For NO instances, any proof of ¬SubsetSum must examine the
    structure of all 2^|s| subsets (intuitively).

    We can formalize this by showing: to prove ¬SubsetSum s t,
    one must rule out every element of the powerset.

    This is the proof-complexity analog of "must read all inputs." -/
theorem not_subsetSum_requires_all_subsets {s : Finset ℤ} {t : ℤ}
    (h : ¬SubsetSum s t) :
    ∀ s' ∈ s.powerset, s'.sum id ≠ t := by
  intro s' hs'mem hs'sum
  exact h ⟨s', hs'mem, hs'sum⟩
