# Lean Formalization Roadmap

## Current State

7 modules, 0 errors, 14 sorries. All building on Lean 4.28.0 + Mathlib v4.28.0.

## Phase 1: Kill Easy Sorries (next session)

### 1.1 `target_necessary` in QueryComplexity.lean
```
YES proof: Finset.univ.sum (fun _ => (1:ℤ)) = ↑n
  → Finset.sum_const, Finset.card_univ, Fintype.card_fin

NO proof: S.sum (fun _ => (1:ℤ)) = ↑S.card ≤ ↑n < ↑n + 1
  → Finset.sum_const, card ≤ card_univ, omega
```

### 1.2 `subsetSumPoly_eval_one` in GeneratingFunction.lean
```
Polynomial.eval 1 (s.prod (fun a => 1 + X^a))
  = s.prod (fun a => Polynomial.eval 1 (1 + X^a))    (eval_prod)
  = s.prod (fun a => 1 + 1^a)                         (eval_add, eval_pow)
  = s.prod (fun _ => 2)                                (one_pow)
  = 2^#s                                               (prod_const)
```

### 1.3 `sum_numSubsetSums` in SubsetSum.lean
```
Partition s.powerset by (fun s' => s'.sum id).
Each partition class has size numSubsetSums s t.
Total = #s.powerset = 2^#s.
→ Finset.sum_card_fiberwise_eq_card
```

## Phase 2: Medium Sorries

### 2.1 `sum_pow_root_of_unity` in Fourier.lean
The geometric series identity. Mathlib may have this as
`geom_sum_eq` or similar. The proof:
```
Σₖ ζᵏ = (ζᴺ - 1)/(ζ - 1) = (1 - 1)/(ζ - 1) = 0
```

### 2.2 `dvd_of_mem_finsetGcd` and `gcd_dvd_subsetSum` in GCD.lean
Need to show GCD divides each element, then dvd_sum.
```
finsetGcd s = fold gcd 0 natAbs s
By fold_induction: gcd divides each folded element
Each a ∈ s has natAbs a divisible by finsetGcd s
Then dvd_sum: if g|aᵢ for all i, then g|Σaᵢ
```

### 2.3 `subsetSumPoly_degree_le` in GeneratingFunction.lean
Induction on s:
```
degree(∏(1+X^a)) ≤ Σ degree(1+X^a) = Σ a
```
Using `Polynomial.natDegree_prod_le`.

## Phase 3: Hard Sorries

### 3.1 `generating_function_expansion` in Fourier.lean
```
∏ᵢ(1 + ωᵃⁱ) = Σ_{S ⊆ [n]} ∏ᵢ∈S ωᵃⁱ
```
This is the fundamental multilinear expansion.
Proof by induction on n:
- n=0: both sides = 1
- n+1: distribute (1+ω^{aₙ₊₁}) and use inductive hypothesis

### 3.2 `subsetSumPoly_coeff_eq_numSolutions` in GeneratingFunction.lean
```
[Xᵗ] ∏(1+Xᵃⁱ) = #{I ⊆ [n] : Σᵢ∈I aᵢ = t}
```
Induction on s: inserting element a multiplies by (1+X^a),
which shifts and adds coefficients — matching the DP recurrence.

### 3.3 `subsetSum_mod` in GCD.lean
The map ℤ → ℤ/mℤ is a ring homomorphism.
Sum commutes with ring homomorphisms.
Image of powerset = powerset of image (modulo duplicates).
Need careful handling of the map on Finsets.

### 3.4 `cjloss_det` in Lattice.lean
Block triangular matrix:
```
det | I  a | = det(I) · det(-t) · (correction from a column)
    | 0 -t |
```
Actually for upper/lower triangular: det = product of diagonal entries.
The CJLOSS matrix is almost triangular — need to argue via cofactor expansion.

## Phase 4: New Modules (future)

### 4.1 DPCorrectness.lean
Formally verify the DP algorithm:
```
dp_correct : ∀ s t, dp_solve s t = true ↔ SubsetSum s t
dp_time : ∀ s t, dp_steps s t ≤ #s * t
```

### 4.2 MeetInMiddle.lean
Formalize Horowitz-Sahni:
```
mitm_correct : ∀ s t, mitm_solve s t = true ↔ SubsetSum s t
mitm_time : ∀ s, mitm_steps s ≤ 2^(#s/2) * poly(#s)
```

### 4.3 Reduction.lean
The 3-SAT → Subset Sum polynomial-time reduction:
```
reduction_correct : ∀ φ, satisfiable φ ↔ SubsetSum (encode φ) (target φ)
reduction_poly : ∀ φ, (encode φ).card ≤ poly(φ.size)
```

### 4.4 PhaseTransition.lean
Formalize the density phase transition:
```
high_density_many_solutions : d > 1 + ε → E[N(t)] → ∞
low_density_few_solutions : d < 1 - ε → E[N(t)] → 0
critical_density_threshold : d = 1 → E[N(t)] = Θ(1)
```

### 4.5 Barriers.lean
Port and extend barrier analysis from zpnenp:
```
relativization_barrier : ∃ A B, P^A = NP^A ∧ P^B ≠ NP^B
natural_proofs_barrier : OWF → ¬∃ natural_proof (f ∉ P/poly)
```

## Connections to zpnenp

Once zpnenp2 is mature, consider:
1. **Merge**: fold best results back into zpnenp
2. **Import**: make zpnenp2 depend on zpnenp (share SubsetSum def)
3. **Bridge**: write theorems connecting zpnenp's structural results
   to zpnenp2's analytic/algebraic results

The ultimate goal: a unified formalization where the structural theory
(zpnenp) and the analytic/algebraic theory (zpnenp2) constrain the
adversary from BOTH sides, narrowing the space of hard instances.
