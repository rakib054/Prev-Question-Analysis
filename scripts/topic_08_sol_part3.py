# -*- coding: utf-8 -*-
"""Part 3 of Topic 08 Solutions: algo-2021-q8c, algo-2019-q8a, algo-2019-q8b"""

sol_2021_q8c = r"""### Solution

---

#### 1. Direct Answer
**YES**, there exists a rich, well-defined class of problems in $\text{NP}$ with this exact property: namely, **any NP-Complete problem** (such as the Boolean Satisfiability Problem (SAT), 3-SAT, Vertex Cover, Clique, Hamiltonian Cycle, or Subset Sum).

If **any single NP-complete problem** is shown to be solvable in deterministic polynomial time (i.e., in $\text{P}$), then **every problem in $\text{NP}$ can be solved in deterministic polynomial time**, which mathematically implies:
$$\mathbf{P = NP}$$

---

#### 2. Formal Theorem Statement
**Theorem**: Let $L^*$ be any NP-complete language ($L^* \in \text{NP-Complete}$). If $L^* \in \text{P}$, then $\text{P} = \text{NP}$.

---

#### 3. Rigorous Mathematical Proof

##### Step 1: Formal Definitions
By definition, a language $L^*$ belongs to the complexity class $\text{NP-Complete}$ if and only if it satisfies two conditions:
1. $L^* \in \text{NP}$ (it is verifiable by a deterministic Turing machine in polynomial time).
2. $L^*$ is **NP-hard**: for every language $L' \in \text{NP}$, $L'$ is polynomial-time Karp-reducible to $L^*$:
   $$\forall L' \in \text{NP}, \quad L' \le_p L^*$$

##### Step 2: Mechanics of Polynomial-Time Karp Reduction ($L' \le_p L^*$)
By the definition of polynomial-time reducibility ($L' \le_p L^*$), there exists a deterministic reduction algorithm (a mapping function) $f: \Sigma^* \to \Sigma^*$ such that:
1. For every string $x \in \Sigma^*$:
   $$x \in L' \iff f(x) \in L^*$$
2. The reduction algorithm $f$ runs in polynomial time on the length of input $x$. That is, there exist constants $c_1 > 0$ and $k_1 \ge 1$ such that:
   $$T_f(n) \le c_1 \cdot n^{k_1} \quad \text{where } n = |x|$$
3. Because an algorithm running in time $T$ can write at most $T$ symbols to its output tape, the length of the transformed instance $y = f(x)$ is strictly bounded by:
   $$|y| = |f(x)| \le T_f(n) \le c_1 \cdot n^{k_1}$$

##### Step 3: Assumption of Polynomial Solvability ($L^* \in \text{P}$)
By the hypothesis of the theorem, assume $L^* \in \text{P}$.
By definition of the class $\text{P}$, there exists a deterministic algorithm $\mathcal{A}^*$ that decides membership in $L^*$ in polynomial time. That is, there exist constants $c_2 > 0$ and $k_2 \ge 1$ such that for any instance $y$:
$$\mathcal{A}^*(y) = \begin{cases} \text{ACCEPT} & \text{if } y \in L^* \\ \text{REJECT} & \text{if } y \notin L^* \end{cases}$$
and the running time of $\mathcal{A}^*$ on input $y$ is bounded by:
$$T_{\mathcal{A}^*}(|y|) \le c_2 \cdot |y|^{k_2}$$

##### Step 4: Constructing a Deterministic Decider for Arbitrary $L' \in \text{NP}$
Let $L'$ be an **arbitrary, unconstrained** language in $\text{NP}$. We construct a new deterministic algorithm $\mathcal{A}'$ to decide $L'$ on any input string $x \in \Sigma^*$:

```text
Algorithm A'(x):
    // Step 1: Transform instance x of L' into instance y of L*
    y = f(x)
    
    // Step 2: Decide membership of y in L* using algorithm A*
    result = A*(y)
    
    // Step 3: Return the identical verdict
    return result
```

```text
Input x (Length n) ---> [ Reduction f: O(n^k1) ] ---> Transformed y (Length <= c1*n^k1)
                                                                 |
                                                                 v
Output Verdict <------- [ Algorithm A*: O(|y|^k2) ] <------------+
```

##### Step 5: Proof of Correctness
For any string $x \in \Sigma^*$:
$$\mathcal{A}'(x) = \text{ACCEPT} \iff \mathcal{A}^*(f(x)) = \text{ACCEPT} \iff f(x) \in L^*$$
From the fundamental equivalence property of the reduction $f$:
$$f(x) \in L^* \iff x \in L'$$
Therefore:
$$\mathcal{A}'(x) = \text{ACCEPT} \iff x \in L'$$
Thus, algorithm $\mathcal{A}'$ correctly decides membership in $L'$.

##### Step 6: Rigorous Running Time Derivation
The total execution time of algorithm $\mathcal{A}'$ on an input $x$ of length $n = |x|$ is the sum of the reduction time and the decision time:
$$T_{\mathcal{A}'}(n) = T_f(n) + T_{\mathcal{A}^*}(|f(x)|)$$
Substituting the polynomial bounds established in Steps 2 and 3:
$$T_{\mathcal{A}'}(n) \le c_1 \cdot n^{k_1} + c_2 \cdot (|f(x)|)^{k_2}$$
$$T_{\mathcal{A}'}(n) \le c_1 \cdot n^{k_1} + c_2 \cdot \left( c_1 \cdot n^{k_1} \right)^{k_2}$$
$$T_{\mathcal{A}'}(n) \le c_1 \cdot n^{k_1} + (c_2 \cdot c_1^{k_2}) \cdot n^{k_1 \cdot k_2}$$

Since $c_1, c_2, k_1,$ and $k_2$ are fixed constants independent of $n$, the product $k_1 \cdot k_2$ is a fixed constant. Therefore:
$$T_{\mathcal{A}'}(n) = O\left( n^{k_1 \cdot k_2} \right)$$
Because the composition of two polynomial functions is strictly a polynomial function, $\mathcal{A}'$ is a **deterministic polynomial-time algorithm** for $L'$.

##### Step 7: Final Conclusion
1. Since $\mathcal{A}'$ decides $L'$ in deterministic polynomial time, it follows that:
   $$L' \in \text{P}$$
2. Because $L'$ was chosen as an **arbitrary** language in $\text{NP}$, every language in $\text{NP}$ must belong to $\text{P}$:
   $$\text{NP} \subseteq \text{P}$$
3. It is already a known theorem that $\text{P} \subseteq \text{NP}$ (every polynomial-time solvable problem is trivially polynomial-time verifiable).
4. Combining both set inclusions:
   $$\text{P} \subseteq \text{NP} \quad \text{and} \quad \text{NP} \subseteq \text{P} \implies \mathbf{P = NP}$$
This completes the formal proof. $\blacksquare$

---

#### 4. Concrete Examples of Such Problems
Any problem classified as NP-complete can serve as the catalyst for $\text{P} = \text{NP}$:
1. **Boolean 3-Satisfiability (3-SAT)**: If an algorithm decides any 3-CNF formula of size $m$ in deterministic $O(m^2)$ time, then $\text{P} = \text{NP}$.
2. **Vertex Cover (Decision)**: If an algorithm decides whether a graph has a vertex cover of size $\le k$ in deterministic $O(|V|^3)$ time, then $\text{P} = \text{NP}$.
3. **Traveling Salesperson Problem (Decision)**: If an algorithm decides whether a tour of cost $\le K$ exists in deterministic $O(n^4)$ time, then $\text{P} = \text{NP}$.
4. **Clique Problem (Decision)**: If an algorithm decides whether a graph contains a complete subgraph of size $k$ in deterministic polynomial time, then $\text{P} = \text{NP}$."""


sol_2019_q8a = r"""### Solution

---

#### 1. Why Do We Need Non-deterministic Algorithms?

In classical computing, physical machines operate deterministically: each step follows uniquely from the previous state according to immutable physical laws. However, theoretical computer science relies fundamentally on the mathematical model of **Non-deterministic Algorithms**. We need non-deterministic algorithms for the following foundational reasons:

##### A. Characterizing the Boundary of Efficient Verification (The Class NP)
- Many of the most critical computational problems in science, mathematics, and engineering (e.g., protein folding, cryptography, routing, scheduling) share an asymmetric property: **finding** a solution from scratch appears to require exponential exhaustive search, but **verifying** a proposed solution takes only polynomial time.
- Non-deterministic algorithms provide the formal mathematical framework to define this exact phenomenon. The complexity class $\text{NP}$ is defined as the set of languages accepted by a **Non-deterministic Turing Machine (NDTM)** in polynomial time.
- Without non-deterministic algorithms, we would lack the formal theoretical machinery to distinguish between problems solvable in polynomial time ($\text{P}$) and problems verifiable in polynomial time ($\text{NP}$).

##### B. Decoupling Search from Verification
A non-deterministic algorithm cleanly decomposes complex problem-solving into two independent conceptual phases:
1. **The Guessing Phase**: Generates candidate solution certificates non-deterministically without worrying about how they were found.
2. **The Verification Phase**: Rigorously evaluates the candidate certificate using a deterministic polynomial-time test.
This separation allows researchers to isolate the intrinsic structural difficulty of a problem from the algorithmic mechanics of searching for candidates.

##### C. Proving Computational Intractability & Lower Bounds
- By understanding that certain problems require non-deterministic branching to be solved in polynomial time, theoretical computer science established the theory of **NP-Completeness** (Cook-Levin Theorem, Karp's reductions).
- When a software engineer proves a practical problem is NP-complete, it signals that designing an exact polynomial-time deterministic algorithm is almost certainly impossible. This saves thousands of hours of futile effort and immediately directs resources toward approximation algorithms, randomized algorithms, or heuristics.

##### D. Conceptual Precursor to Modern Practical Paradigms
Non-deterministic algorithms serve as the theoretical idealization that inspired key practical paradigms:
- **Randomized Algorithms (Monte Carlo & Las Vegas)**: Approximates non-deterministic choice through pseudo-random number generators.
- **Quantum Computing**: Quantum superposition allows a quantum register to evaluate $2^n$ computational states simultaneously, directly mirroring non-deterministic state branching.
- **AI & Heuristic Search**: Backtracking, branch-and-bound, and genetic algorithms are practical implementations that navigate non-deterministic search spaces.

---

#### 2. Deterministic Search

##### Problem Statement
Given an unsorted array $A[1 \dots n]$ of $n$ elements and a target search key $x$, determine whether $x$ is present in $A$. If found, return the index $i$ such that $A[i] = x$; otherwise, return $-1$.

##### Deterministic Algorithm (Linear Search)
```text
Algorithm DeterministicSearch(A, n, x):
    // Input: Array A[1..n], size n, search target x
    // Output: Index i where A[i] == x, or -1 if x is not in A
    
    for i = 1 to n do:
        if A[i] == x then:
            return i        // Key found at index i
            
    return -1               // Key not present after inspecting all n elements
```

##### Time Complexity of Deterministic Search:
- **Best Case**: The target is located at the first position $A[1]$. Requires $1$ comparison:
  $$T_{\text{best}}(n) = O(1)$$
- **Worst Case**: The target is at the final position $A[n]$ or does not exist in $A$. The algorithm must systematically inspect all $n$ elements sequentially:
  $$T_{\text{worst}}(n) = O(n)$$
- **Average Case**: Assuming uniform probability of key distribution:
  $$T_{\text{avg}}(n) = \frac{n + 1}{2} = O(n)$$

---

#### 3. Converting Deterministic Search into Non-deterministic Search

##### Conceptual Transformation
In deterministic search, the algorithm must sequentially step through indices $1, 2, \dots, n$ until a match is found.

In **non-deterministic search**, the machine uses the non-deterministic primitive `Choice(1, n)` to **guess the exact index** $j \in \{1, 2, \dots, n\}$ in a single step ($O(1)$ time). It then immediately executes a deterministic verification check on $A[j]$:
- If $A[j] == x$, it invokes `Success()` and returns $j$.
- If $A[j] \ne x$, that branch invokes `Failure()`.

##### Non-deterministic Search Algorithm
```text
Algorithm NonDeterministicSearch(A, n, x):
    // Input: Array A[1..n], size n, target search key x
    // Output: Index j if x is found; otherwise triggers Failure
    
    // -------------------------------------------------------------
    // PHASE 1: Guessing Phase (Non-deterministically guess the target index)
    // -------------------------------------------------------------
    j = Choice(1, n)        // Guesses an index between 1 and n in O(1) time
    
    // -------------------------------------------------------------
    // PHASE 2: Verification Phase (Deterministically verify the guess)
    // -------------------------------------------------------------
    if A[j] == x then:
        Success()           // Key successfully verified at index j!
        return j
    else:
        Failure()           // Guess was incorrect; prune this execution branch
```

---

#### 4. Correctness and Time Complexity Analysis

##### A. Correctness Analysis
- **If $x \in A$**: There exists at least one index $k \in \{1, \dots, n\}$ such that $A[k] = x$. The non-deterministic machine branches into $n$ parallel paths for $j \in \{1, \dots, n\}$. The specific branch where `Choice(1, n)` selected $j = k$ evaluates `A[k] == x` to True, invokes `Success()`, and outputs $k$. By the formal definition of non-deterministic acceptance, the algorithm accepts $x$.
- **If $x \notin A$**: For all $j \in \{1, \dots, n\}$, $A[j] \ne x$. Every single computation branch evaluates `A[j] == x` to False and invokes `Failure()`. No branch reaches `Success()`, so the algorithm correctly rejects.

##### B. Time Complexity Analysis
1. **Guessing Phase**:
   - `j = Choice(1, n)`: Non-deterministic choice executes in $O(1)$ time in the NDTM model.
2. **Verification Phase**:
   - Array access `A[j]`: $O(1)$ time.
   - Equality comparison `A[j] == x`: $O(1)$ time.
   - Calling `Success()` and returning $j$: $O(1)$ time.
3. **Total Non-deterministic Time Complexity**:
   $$T_{\text{ND}}(n) = T_{\text{guess}} + T_{\text{verify}} = O(1) + O(1) = \mathbf{O(1)}$$

---

#### 5. Comparison: Deterministic vs. Non-deterministic Search

| Dimension | Deterministic Search (Linear) | Non-deterministic Search |
| :--- | :--- | :--- |
| **Execution Model** | Sequential, single computational trajectory | Multi-path branching across all possibilities |
| **Primitives Used** | Iterative loop (`for`, `while`) | `Choice(1, n)`, `Success()`, `Failure()` |
| **Time Complexity** | Worst-case: $\mathbf{O(n)}$ | Non-deterministic: $\mathbf{O(1)}$ |
| **Search Strategy** | Exhaustively scans elements one by one | Guesses the correct index in 1 step; verifies in 1 step |
| **Hardware Realizability** | Directly executable on physical classical CPUs | Hypothetical theoretical construct (or quantum parallel search) |"""


sol_2019_q8b = r"""### Solution

---

#### 1. Statement to Justify
$$\text{\"The Halting Problem is an NP-hard problem that is not in NP.\"}$$

To justify this statement rigorously, we must prove two independent mathematical assertions:
1. **Assertion 1**: The Halting Problem is **NP-hard** ($H_{\text{TM}} \in \text{NP-Hard}$).
2. **Assertion 2**: The Halting Problem is **NOT in NP** ($H_{\text{TM}} \notin \text{NP}$).

---

#### 2. Formal Definition of the Halting Problem ($H_{\text{TM}}$)

Let $M$ denote a standard Deterministic Turing Machine (DTM) encoded as a finite binary string $\langle M \rangle$, and let $w \in \Sigma^*$ denote an input string.

The **Halting Problem** (denoted $H_{\text{TM}}$ or $A_{\text{TM}}$) is the formal language consisting of all machine-input pairs $\langle M, w \rangle$ such that $M$ halts (either by accepting or rejecting) when executed on input $w$:
$$H_{\text{TM}} = \left\{ \langle M, w \rangle \;\middle|\; M \text{ is a Turing Machine and } M \text{ halts on input } w \right\}$$

##### Alan Turing's Undecidability Theorem (1936):
**Theorem**: The Halting Problem $H_{\text{TM}}$ is **undecidable** (non-recursive).
*Proof Summary*: By Cantor's diagonalization argument, assuming the existence of a decider $H(\langle M, w \rangle)$ allows the construction of an adversarial machine $D(\langle M \rangle)$ that halts if and only if $M$ does not halt on its own description. Running $D(\langle D \rangle)$ yields an immediate logical contradiction ($D$ halts on $\langle D \rangle \iff D$ does not halt on $\langle D \rangle$). Thus, no such decider can exist.

---

#### 3. Justification of Assertion 1: The Halting Problem is NP-Hard

##### A. Definition of NP-Hard
A language $B$ is **NP-hard** if every language $L$ in the complexity class $\text{NP}$ can be reduced to $B$ via a polynomial-time Karp reduction:
$$\forall L \in \text{NP}, \quad L \le_p B$$

##### B. Strategy of Proof via Known NP-Complete Problem
By the transitivity of polynomial-time reductions, if we can reduce **any known NP-complete problem** to $H_{\text{TM}}$ in polynomial time, then every problem in $\text{NP}$ reduces to $H_{\text{TM}}$, proving that $H_{\text{TM}}$ is NP-hard.

We select the canonical NP-complete problem: **Boolean 3-Satisfiability (3-SAT)**.
$$\text{Claim: } \text{3-SAT} \le_p H_{\text{TM}}$$

##### C. Construction of the Polynomial-Time Reduction
Let $\phi(x_1, x_2, \dots, x_n)$ be an arbitrary instance of 3-SAT consisting of $m$ clauses over $n$ Boolean variables.

We construct a reduction algorithm $f$ that takes the formula $\phi$ as input and constructs the string description of a specific Turing Machine $M_\phi$:

```text
Algorithm for Turing Machine M_phi (ignores its tape input string):
    1. Systematically iterate through each of the 2^n possible truth assignments
       tau in {0, 1}^n for variables (x_1, x_2, ..., x_n).
    2. For each assignment tau:
           Evaluate formula phi under assignment tau.
           If phi(tau) == TRUE then:
               HALT and ACCEPT immediately.
    3. If all 2^n assignments have been evaluated and none satisfied phi:
           Enter an explicit infinite loop:
           while (true) { /* loop forever, never halt */ }
```

The reduction maps instance $\phi$ to the pair:
$$f(\phi) = \langle M_\phi, \epsilon \rangle$$
where $\epsilon$ is the empty input string.

##### D. Polynomial-Time Complexity of the Reduction
- Note that the reduction function $f$ **does not execute** the machine $M_\phi$!
- The reduction algorithm merely outputs the **textual program code (description)** $\langle M_\phi \rangle$.
- Writing out the code for $M_\phi$ involves writing a standardized nested loop template and embedding the literal formula $\phi$ into the evaluation check.
- The description $\langle M_\phi \rangle$ has length proportional to $|\phi| = O(n + m)$.
- Constructing and writing $\langle M_\phi \rangle$ takes deterministic time:
  $$T_f(|\phi|) = O(|\phi|) = O(n + m)$$
  which is strictly polynomial in the size of the 3-SAT instance!

##### E. Equivalence of Instances
We now verify that $\phi \in \text{3-SAT} \iff f(\phi) \in H_{\text{TM}}$:
1. **Forward Direction ($\implies$)**:
   - Suppose $\phi \in \text{3-SAT}$.
   - Then there exists at least one satisfying truth assignment $\tau^* \in \{0, 1\}^n$ such that $\phi(\tau^*) = \text{True}$.
   - When $M_\phi$ is executed, its search loop eventually reaches $\tau^*$, evaluates $\phi(\tau^*) = \text{True}$, and executes step 2: **HALT**.
   - Because $M_\phi$ halts on $\epsilon$, $\langle M_\phi, \epsilon \rangle \in H_{\text{TM}}$.
2. **Reverse Direction ($\impliedby$)**:
   - Suppose $\phi \notin \text{3-SAT}$ (formula $\phi$ is unsatisfiable).
   - Then for all $2^n$ assignments $\tau$, $\phi(\tau) = \text{False}$.
   - The loop in $M_\phi$ completes all $2^n$ iterations without halting, and reaches step 3.
   - Step 3 enters an infinite loop, so $M_\phi$ **never halts**.
   - Therefore, $\langle M_\phi, \epsilon \rangle \notin H_{\text{TM}}$.

Since $\phi \in \text{3-SAT} \iff \langle M_\phi, \epsilon \rangle \in H_{\text{TM}}$ and $f$ is computable in polynomial time:
$$\text{3-SAT} \le_p H_{\text{TM}}$$
Because 3-SAT is NP-complete, it follows by transitivity that **the Halting Problem $H_{\text{TM}}$ is NP-hard**. $\blacksquare$

---

#### 4. Justification of Assertion 2: The Halting Problem is NOT in NP

##### A. Theoretical Membership Condition for NP
By definition, the class $\text{NP}$ contains only decision problems that can be decided by a Non-deterministic Turing Machine in polynomial time:
$$\text{NP} = \bigcup_{k \ge 1} \text{NTIME}(n^k)$$
Equivalently, a language $L \in \text{NP}$ if and only if there exists a deterministic polynomial-time verifier $V(w, c)$ and a polynomial $p$ such that:
$$w \in L \iff \exists c \text{ with } |c| \le p(|w|) \text{ such that } V(w, c) = \text{ACCEPT}$$

##### B. Decidability Invariant of Class NP
- **Fundamental Theorem**: **Every language in $\text{NP}$ is decidable** ($\text{NP} \subset \text{R}$, where $\text{R}$ is the class of Recursive / Decidable languages).
- *Proof*: Let $L \in \text{NP}$. Then $L$ is decidable by an NDTM $M$ in time $p(n)$. We can construct a deterministic Turing Machine $M_{\text{det}}$ that simulates $M$ by systematically exploring all branches of $M$'s computation tree using breadth-first search (BFS).
- The computation tree has depth at most $p(n)$ and finite branching factor $b \le |Q| \cdot |\Gamma| \cdot 2$.
- The total number of nodes in the computation tree is at most $b^{p(n)} = 2^{O(p(n))}$.
- $M_{\text{det}}$ simulates each branch step-by-step. Since the tree is finite, $M_{\text{det}}$ is guaranteed to halt on all inputs in deterministic time $O(2^{p(n)})$.
- Therefore, **any language in $\text{NP}$ can be decided deterministically in finite (exponential) time**.

##### C. The Contradiction
1. Turing's 1936 theorem proved that the Halting Problem $H_{\text{TM}}$ is **provably undecidable** ($H_{\text{TM}} \notin \text{R}$).
2. Suppose for the sake of contradiction that:
   $$H_{\text{TM}} \in \text{NP}$$
3. Since every language in $\text{NP}$ is decidable ($\text{NP} \subset \text{R}$):
   $$H_{\text{TM}} \in \text{NP} \implies H_{\text{TM}} \in \text{R}$$
4. This directly contradicts the established fact that $H_{\text{TM}}$ is undecidable ($H_{\text{TM}} \notin \text{R}$).
5. Therefore, the assumption must be false, proving that:
   $$\mathbf{H_{\text{TM}} \notin NP}$$

##### D. Why Polynomial Verification Fails for Halting
- If an instance $\langle M, w \rangle \in H_{\text{TM}}$, the machine halts after $T$ steps. However, $T$ cannot be bounded by any polynomial function of $|\langle M, w \rangle|$. In fact, $T$ can grow faster than any computable function (e.g., the Busy Beaver function $\Sigma(n)$).
- Therefore, no polynomial-length certificate can witness the halting of an arbitrary Turing machine, and no polynomial-time algorithm can verify it.

---

#### 5. Conclusion and Structural Classification
Combining both proofs:
1. $H_{\text{TM}}$ is **NP-hard** because $\text{3-SAT} \le_p H_{\text{TM}}$.
2. $H_{\text{TM}}$ is **not in NP** because $H_{\text{TM}}$ is undecidable.

In the complexity landscape, the Halting Problem lies strictly in the outer region:
$$H_{\text{TM}} \in \mathbf{NP\text{-Hard} \setminus NP}$$

```text
+-----------------------------------------------------------------------+
|                           NP-HARD PROBLEMS                            |
|                                                                       |
|   +---------------------------------------------------------------+   |
|   |         UNDECIDABLE REGION (NP-Hard not in NP)                |   |
|   |                                                               |   |
|   |               * THE HALTING PROBLEM (H_TM) *                  |   |
|   |                                                               |   |
|   +---------------------------------------------------------------+   |
|                                                                       |
|           +-----------------------------------------------+           |
|           |                   NP CLASS                    |           |
|           |                                               |           |
|           |   +---------------+       +---------------+   |           |
|           |   |       P       |       |  NP-COMPLETE  |   |           |
|           |   |  (Polynomial  |       |   (3-SAT,     |   |           |
|           |   |   Solvable)   |       |    Clique)    |   |           |
|           |   +---------------+       +---------------+   |           |
|           +-----------------------------------------------+           |
+-----------------------------------------------------------------------+
```"""
