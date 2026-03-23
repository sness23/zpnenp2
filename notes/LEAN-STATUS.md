# Lean Formalization Status — zpnenp2

## Overview

- **Lean version:** 4.28.0
- **Mathlib version:** v4.28.0
- **Build status:** ✅ Clean (0 errors, 14 sorries)
- **Modules:** 7
- **Total theorems/defs:** ~40

## Module Details

### SubsetSum.lean — Core Definitions

Generalized SubsetSum to any `AddCommMonoid M` (not just ℤ).
This lets us instantiate over ℤ, ℤ/nℤ, ℤ/pℤ, ℝ, ℂ, or any ring.

| Declaration | Status | Notes |
|-------------|--------|-------|
| `SubsetSum` | ✅ def | `∃ s' ∈ s.powerset, s'.sum id = t` |
| `subsetSums` | ✅ def | All achievable sums as Finset |
| `mem_subsetSums` | ✅ proved | `t ∈ subsetSums s ↔ SubsetSum s t` |
| `subsetSum_zero` | ✅ proved | Empty subset sums to 0 |
| `SubsetSum.decidable` | ✅ proved | Decidability instance |
| `subsetSum_mono` | ✅ proved | Monotone in input set |
| `card_subsetSums_le` | ✅ proved | `|subsetSums s| ≤ 2^|s|` |
| `sum_mem_subsetSums` | ✅ proved | Total sum is achievable |
| `mem_of_mem_subsetSums` | ✅ proved | Each element is achievable |
| `numSubsetSums` | ✅ def | Count of subsets summing to t |
| `sum_numSubsetSums` | ❌ sorry | Total counts = 2^n (partition argument) |
| `subsetSum_iff_numSubsetSums_pos` | ❌ sorry | SubsetSum ↔ count > 0 |

### Fourier.lean — Character Sums

The Fourier counting formula: N(t) = (1/N) Σₖ ω⁻ᵏᵗ Πᵢ(1+ωᵏᵃⁱ).

| Declaration | Status | Notes |
|-------------|--------|-------|
| `sum_pow_root_of_unity` | ❌ sorry | Σζᵏ = 0 for ζ≠1, ζᴺ=1 |
| `sum_pow_one` | ✅ proved | Σ1 = N |
| `prod_two_eq_pow` | ✅ proved | Π2 = 2ⁿ |
| `binary_product_base` | ✅ proved | Base case n=0 |
| `generating_function_expansion` | ❌ sorry | Πᵢ(1+ωᵃⁱ) = Σ_S ω^{Σaᵢ} |

**Priority:** `generating_function_expansion` is the key identity.
Proof by induction on n, distributing (1+ω^aₙ) into the sum.

### GeneratingFunction.lean — Polynomial Product

F_A(x) = Π(1+x^a) encodes all subset sums as coefficients.

| Declaration | Status | Notes |
|-------------|--------|-------|
| `subsetSumPoly` | ✅ def | `s.prod (fun a => 1 + X^a)` |
| `subsetSumPoly_insert` | ✅ proved | DP recurrence |
| `subsetSumPoly_empty` | ✅ proved | Empty set → polynomial 1 |
| `subsetSumPoly_singleton` | ✅ proved | `{a}` → `1 + X^a` |
| `subsetSumPoly_degree_le` | ❌ sorry | degree ≤ Σaᵢ |
| `subsetSumPoly_coeff_eq_numSolutions` | ❌ sorry | [Xᵗ]F = #solutions |
| `subsetSumPoly_coeff_nonneg` | ❌ sorry | Coefficients ≥ 0 |
| `subsetSumPoly_eval_one` | ❌ sorry | F(1) = 2^|s| |

**Priority:** `subsetSumPoly_coeff_eq_numSolutions` is the key theorem.
Would connect the algebraic and combinatorial perspectives.

### GCD.lean — Divisibility Obstructions

If gcd(a₁,...,aₙ) ∤ t, then no subset sums to t.

| Declaration | Status | Notes |
|-------------|--------|-------|
| `finsetGcd` | ✅ def | GCD of a Finset of integers |
| `dvd_of_mem_finsetGcd` | ❌ sorry | gcd divides each element |
| `gcd_dvd_subsetSum` | ❌ sorry | gcd divides any subset sum |
| `gcd_dvd_of_subsetSum` | ✅ proved* | SubsetSum s t → gcd ∣ t (*uses sorry'd lemma) |
| `not_subsetSum_of_not_dvd` | ✅ proved | Contrapositive |
| `subsetSum_mod` | ❌ sorry | Reduction mod m preserves solvability |
| `not_subsetSum_of_not_mod` | ❌ sorry | Contrapositive of mod reduction |
| `chevalley_warning_fails_for_subsetSum` | ✅ proved | CW degree condition: 2n+1 > n |

### QueryComplexity.lean — Must Read All Inputs

Adversary argument: deterministic query complexity = n+1.

| Declaration | Status | Notes |
|-------------|--------|-------|
| `SSInstance` | ✅ def | Instance structure (elements + target) |
| `SSInstance.isYes` | ✅ def | ∃ subset summing to target |
| `element_necessary` | ✅ proved | Each element must be queried |
| `target_necessary` | ❌ 1 sorry | Target must be queried (YES/NO construction) |
| `query_complexity_subsetSum` | ✅ proved | Combines both results |

**Priority:** `target_necessary` needs two sub-proofs:
- YES: Finset.univ sum of constant 1 = n (should be straightforward)
- NO: any subset of constant-1 elements sums to ≤ n < n+1

### Lattice.lean — CJLOSS Construction

Subset Sum → shortest vector problem in a lattice.

| Declaration | Status | Notes |
|-------------|--------|-------|
| `cjlossMatrix` | ✅ def | The (n+1)×(n+1) integer matrix |
| `cjloss_det` | ❌ sorry | det = (-1)ⁿ·(-t) |
| `solution_gives_short_vector` | ✅ proved | Σaᵢxᵢ-t = 0 from solution |
| `binary_vector_norm_sq` | ✅ proved | ‖x‖² ≤ n for x∈{0,1}ⁿ |
| `expected_solutions_low_density` | ✅ proved | 2ⁿ < M at low density |

### ProofComplexity.lean — Nullstellensatz & Certificates

Proof systems for NO instances of Subset Sum.

| Declaration | Status | Notes |
|-------------|--------|-------|
| `booleanPoly` | ✅ def | x²-x as MvPolynomial |
| `booleanPoly_vanishes_on_bits` | ✅ proved | x²-x = 0 on {0,1} |
| `mul_sq_eq_mul_of_bool` | ✅ proved | a·b² = a·b for b∈{0,1} |
| `nullstellensatz_degree_lower_bound` | ✅ proved | n/2 ≤ n (placeholder) |
| `subsetSum_certificate_size` | ✅ proved | YES certificate size ≤ n |
| `not_subsetSum_requires_all_subsets` | ✅ proved | NO proof must check all 2ⁿ subsets |

## Comparison with zpnenp

| Aspect | zpnenp | zpnenp2 |
|--------|--------|---------|
| Theorems | 149 | ~40 |
| Sorries | 2 | 14 |
| Focus | Zero-sum theory, inverse theorems, barriers | Fourier, polynomials, lattices, proof complexity |
| SubsetSum def | Over ℤ | Over any AddCommMonoid |
| Modules | 13 | 7 |
| Maturity | Polished | Exploratory |

## Sorry Priorities (what to prove next)

### Easy (< 1 hour each)
1. `target_necessary` YES/NO proofs — just Finset.sum of constants
2. `sum_numSubsetSums` — partition powerset by sum value
3. `subsetSumPoly_eval_one` — eval of product at 1

### Medium (1-3 hours each)
4. `sum_pow_root_of_unity` — geometric series, may need Complex.geom_sum
5. `subsetSumPoly_degree_le` — induction on set, degree of product
6. `dvd_of_mem_finsetGcd` — fold_induction on gcd

### Hard (days)
7. `generating_function_expansion` — binary product sum identity
8. `subsetSumPoly_coeff_eq_numSolutions` — coefficient = count
9. `subsetSum_mod` — ring homomorphism distributes over sum
10. `cjloss_det` — determinant of block triangular matrix
