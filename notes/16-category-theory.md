# Category Theory & Subset Sum

## Categorical Perspectives on Complexity

### The Category of NP Problems

Define a category **NP** where:
- **Objects:** NP decision problems (language + polynomial verifier)
- **Morphisms:** Polynomial-time reductions

$$\text{Hom}_{\text{NP}}(L_1, L_2) = \{f : \Sigma^* \to \Sigma^* \mid f \text{ poly-time},\, x \in L_1 \iff f(x) \in L_2\}$$

**NP-complete problems** are the **terminal objects** (up to isomorphism) in this category.

**Subset Sum** is terminal: for every $L \in \text{NP}$, there exists $f : L \to \text{SubsetSum}$.

### Polynomial Functors

A **polynomial functor** $F : \mathbf{Set} \to \mathbf{Set}$:

$$F(X) = \sum_{n \in \mathbb{N}} A_n \times X^n$$

The Subset Sum generating function is a polynomial functor evaluation:

$$F_A(X) = \prod_{a \in A} (1 + X^a) = \sum_t c_t X^t$$

where $c_t$ counts the number of subsets summing to $t$.

### Monoidal Categories and Sumsets

The sumset operation $A + B$ makes the category of finite subsets of an abelian group into a **monoidal category:**

- Objects: finite subsets of $G$
- Morphisms: inclusions
- Tensor product: $A \otimes B = A + B$
- Unit: $\{0\}$

**Cauchy-Davenport** is a statement about the size of tensor products in this category.

## Topos Theory

### Effective Topos

The **effective topos** $\mathcal{E}\text{ff}$ is a category where:
- Objects are "computable sets" (sets with a numbering)
- Morphisms are computable functions

**NP in the effective topos:** An NP predicate is a $\Sigma_1^0$ statement — there exists a witness (computable search).

### Realizability

**Kleene realizability:** A formula $\phi$ is realized by a number $e$ if $e$ is an index for a Turing machine that "witnesses" $\phi$.

**NP realizability:** $\exists x\, P(x, y)$ is realized iff there's a TM that on input $y$ finds $x$ with $P(x, y)$.

**P = NP in realizability:** Would mean every $\Sigma_1^0$ formula has a polynomial-time realizer.

## Operads and Algebraic Theories

### Subset Sum as an Algebra

The subset sum operation defines an **algebra over the operad of finite sets:**

$$\mu : \{0,1\}^n \to \mathbb{Z}, \quad \mu(x) = \sum a_i x_i$$

This is a morphism from the free Boolean algebra on $n$ generators to $(\mathbb{Z}, +)$.

### Lawvere Theories

A **Lawvere theory** for the Subset Sum predicate:
- Sort: $\mathbb{Z}$
- Operations: $a_1, \ldots, a_n$ (constants) and $+$ (binary)
- Axioms: associativity, commutativity of $+$

The **models** of this theory in $\{0,1\}^n$ are exactly the Subset Sum solutions.

## Adjunctions and Galois Connections

### The Hardness Galois Connection

Define an order on NP problems by reducibility:

$$L_1 \leq_p L_2 \iff L_1 \leq_p^m L_2 \quad \text{(many-one poly-time reduction)}$$

This gives a **preorder** on NP. The equivalence classes are the **polynomial-time degrees**.

**Galois connection:** Between the lattice of complexity classes and the lattice of resource bounds:

$$\text{TIME}(f) \dashv \text{class of problems solvable in time } f$$

### Enriched Categories

Think of NP as enriched over the category of polynomial-time functions: the "hom-set" between two problems is the set of reductions, which itself has structure (composition, identity).

## Functorial Semantics

### Polynomial-Time Functors

Define a category $\mathbf{PolyTime}$ of polynomial-time computable functions.

**Functor $\Phi : \mathbf{PolyTime} \to \mathbf{Set}$:** Maps each polynomial-time function to its graph.

**NP problems as sheaves:** An NP problem is a "sheaf" on $\mathbf{PolyTime}$ — locally (on polynomial-time patches), it looks like a decidable predicate, but globally it may not be decidable.

## Lean Formalization

### Mathlib Resources
- `Mathlib.CategoryTheory.Monoidal` — monoidal categories
- `Mathlib.CategoryTheory.Adjunction` — adjunctions
- `Mathlib.CategoryTheory.Limits` — limits and colimits
- `Mathlib.Order.GaloisConnection` — Galois connections

### Targets
1. **Category of NP problems** — define objects and morphisms
2. **Subset Sum as terminal object** — NP-completeness categorically
3. **Sumset monoidal structure** — clean and useful
4. **Galois connection of complexity** — elegant framework
