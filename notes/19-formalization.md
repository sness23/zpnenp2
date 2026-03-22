# Proof Assistants & Formalization for Subset Sum / NP-Completeness

## Lean 4 and Mathlib

### Current State of Computability in Mathlib

Mathlib has basic computability theory:
- `Mathlib.Computability.TuringMachine` — multi-tape TMs (TM0, TM1, TM2)
- `Mathlib.Computability.Halting` — halting problem undecidability
- `Mathlib.Computability.Reduce` — many-one reducibility
- `Mathlib.Computability.NFA` / `Mathlib.Computability.DFA` — automata
- `Mathlib.Computability.Primrec` — primitive recursive functions
- `Mathlib.Computability.Partrec` — partial recursive functions

### What's Missing in Mathlib

1. **No definition of P or NP** as complexity classes
2. **No polynomial-time Turing machines**
3. **No Cook-Levin theorem**
4. **No NP-completeness** of any problem
5. **No polynomial-time reductions**

This is the fundamental gap. Formalizing "Subset Sum is NP-complete" in full rigor requires:

$$\text{NP-complete}(L) \iff L \in \text{NP} \wedge \forall L' \in \text{NP},\, L' \leq_p L$$

which needs a formal definition of polynomial time.

### Approaches to Defining Polynomial Time in Lean

#### Approach A: Abstract (Mathematical)

```lean
-- "There exists a polynomial-time verifier"
def InNP (L : Set (List Bool)) : Prop :=
  ∃ (V : List Bool → List Bool → Prop) (p : ℕ → ℕ),
    Polynomial p ∧
    (∀ x, x ∈ L ↔ ∃ c, c.length ≤ p x.length ∧ V x c) ∧
    (∀ x c, Decidable (V x c))
```

**Pros:** Easy to state, matches mathematical usage.
**Cons:** No actual computation model — "Decidable" doesn't capture polynomial time.

#### Approach B: Turing Machine-Based

```lean
-- Explicit TM2 with step counter
def PolyTimeDecidable (L : Set (List Bool)) : Prop :=
  ∃ (M : TM2) (p : Polynomial ℕ),
    ∀ x, M.run x terminates_in (p.eval x.length) steps ∧
    (M.accepts x ↔ x ∈ L)
```

**Pros:** Maximally rigorous — this is the "real" definition.
**Cons:** Extremely painful. TM2 in Mathlib is complex; proving anything about specific TMs is tedious.

#### Approach C: RAM Model / Lambda Calculus

```lean
-- Cost model on a functional language
def PolyTime (f : List Bool → Bool) : Prop :=
  ∃ (e : Expr) (p : Polynomial ℕ),
    (∀ x, eval e x = f x) ∧
    (∀ x, cost e x ≤ p.eval x.length)
```

**Pros:** More natural for functional programming.
**Cons:** Need to define the cost model carefully.

#### Approach D: CSLib's TimeM Monad

Using Karp and Joosten's complexity theory library:

```lean
-- Polynomial-time computation monad
def SubsetSum_InNP : Prop :=
  ∃ (verify : Instance → Certificate → TimeM Bool),
    PolyTime verify ∧ ∀ inst, HasSolution inst ↔ ∃ cert, verify inst cert = true
```

### The zpnenp Approach

Your project (zpnenp) takes a hybrid approach:
- **SubsetSum.lean:** Pure mathematical definition using `Finset`
- **Complexity.lean:** Adversary game + structural analysis
- **NP membership:** Certificate-based (Approach A style)
- **Hardness:** Via structural arguments, not explicit reductions

## Other Proof Assistants

### Coq/Rocq

**Cook-Levin in Coq:** Forster and Smolka (2017) formalized SAT ∈ NP-complete in Coq using:
- Multi-tape Turing machines
- Explicit polynomial bounds
- Full reduction chain

This is the **most complete formalization of NP-completeness** in any proof assistant.

**Key paper:** "Verified Extraction from Coq to OCaml" — extract verified algorithms.

### Isabelle/HOL

- Formalized basic computability (Church's thesis, recursion theory)
- Some NP-hardness results via IMP (simple imperative language)
- Time complexity via big-step semantics with step counters

### Agda

- Cubical Agda can express HoTT-style complexity theory
- Less mature library than Lean/Coq for this topic

## Key Formalization Challenges

### Challenge 1: The Polynomial Time Definition

The "polynomial" in polynomial-time is itself a mathematical object:

$$T(n) \leq p(n) \text{ for some polynomial } p$$

In Lean: `∃ p : Polynomial ℕ, ∀ n, T n ≤ p.eval n`

But showing a specific algorithm runs in polynomial time requires:
1. Defining the algorithm formally
2. Defining a cost model
3. Proving the cost bound

### Challenge 2: Reduction Correctness

A reduction $f : L_1 \to L_2$ requires:
1. $f$ is computable in polynomial time
2. $x \in L_1 \iff f(x) \in L_2$ (correctness)

Both parts need formal proofs. Part (2) is mathematical; Part (1) is computational.

### Challenge 3: The Encoding Problem

Complexity theory works with strings $\{0,1\}^*$. Lean works with rich types (`Finset`, `ℤ`, etc.).

Need: encoding/decoding functions between mathematical objects and binary strings, with polynomial overhead.

$$\text{encode} : \text{Instance} \to \text{List Bool}$$
$$\text{decode} : \text{List Bool} \to \text{Option Instance}$$

### Challenge 4: Church-Turing Thesis

The Church-Turing thesis (all "reasonable" computation models are equivalent) is not provable — it's a meta-mathematical claim.

In Lean: we must **choose** a computation model. Different choices lead to different formalizations of "polynomial time," all provably equivalent (but the equivalence proofs are themselves nontrivial).

## Formalization Roadmap

### Phase 1: Mathematical Core (done in zpnenp)
- Subset Sum definition
- Zero-sum theory
- Structural results

### Phase 2: Complexity Definitions
- Define P, NP abstractly
- Define polynomial-time reductions
- Prove Subset Sum ∈ NP

### Phase 3: NP-Hardness
- Formalize 3-SAT
- Implement the 3-SAT → Subset Sum reduction
- Prove reduction correctness

### Phase 4: NP-Completeness
- Combine Phase 2 and 3
- State and prove: Subset Sum is NP-complete

### Phase 5: Barriers (partially done in zpnenp)
- Formalize relativization argument
- Formalize natural proofs barrier
- Identify what a valid P ≠ NP proof must look like

## Notable Formalization Projects

| Project | System | What's Formalized | Status |
|---------|--------|-------------------|--------|
| Forster-Smolka | Coq | Cook-Levin theorem | Complete |
| CSLib | Lean 4 | TimeM monad, poly-time | Active |
| zpnenp | Lean 4 | Zero-sum ↔ Subset Sum | 149 theorems |
| Complexity Zoo | None | Definitions only | Reference |
