# -*- coding: utf-8 -*-
"""Part 2 of Topic 08 Solutions: algo-2022-q7b, algo-2021-q6a, algo-2021-q6b"""

sol_2022_q7b = r"""### Solution

---

#### 1. Theoretical Framework of Non-deterministic Algorithms

##### A. Deterministic vs. Non-deterministic Computational Models
- In a **deterministic algorithm**, every operation has a single, uniquely determined successor. For any input, execution traces a single, reproducible trajectory through the state space.
- In a **non-deterministic algorithm**, an operation may represent a choice among multiple legal transitions. Conceptually, the machine branches into parallel universes, exploring all valid computational paths simultaneously.

##### B. The Three Non-deterministic Primitives
Formal non-deterministic algorithms are specified using three foundational primitives:
1. `Choice(S)`: Non-deterministically selects an element from a finite candidate set $S$. If at least one element leads to an accepting terminal state, the machine chooses that element. If $S = \{1, 2, \dots, n\}$, `Choice(1, n)` guesses an integer between $1$ and $n$ in $O(1)$ non-deterministic time.
2. `Failure()`: Signals that the current execution branch has reached an inconsistent or invalid state. The current computational branch terminates unsuccessfully and is pruned.
3. `Success()`: Signals that the current execution branch has reached a valid, verified solution. If **any** branch calls `Success()`, the non-deterministic algorithm terminates and accepts the input.

##### C. The Two-Phase Architecture of NP Algorithms
Every non-deterministic polynomial-time algorithm operates in two consecutive stages:
1. **The Guessing Phase (Non-deterministic)**: Uses `Choice()` to generate an arbitrary candidate solution (a certificate or witness) of polynomial size.
2. **The Verification Phase (Deterministic)**: Checks whether the guessed candidate satisfies all problem constraints using a standard deterministic procedure. If the verification succeeds, it calls `Success()`; otherwise, it calls `Failure()`.

---

#### 2. Algorithm Design: Non-deterministic Sorting
Let $A[1 \dots n]$ be an input array of $n$ numbers. The objective is to produce an array $B[1 \dots n]$ containing the exact elements of $A$ arranged in non-decreasing sorted order:
$$B[1] \le B[2] \le \dots \le B[n]$$

##### Algorithm Pseudocode
```text
Algorithm NonDeterministicSort(A, n):
    // Input: Array A[1..n] of n real numbers
    // Output: Array B[1..n] containing elements of A in non-decreasing order
    
    // -------------------------------------------------------------
    // PHASE 1: Guessing Phase (Non-deterministically guess a permutation)
    // -------------------------------------------------------------
    Initialize a boolean array used[1..n] to false
    Initialize an output array B[1..n]
    
    for i = 1 to n do:
        // Non-deterministically guess an index j in the range [1, n]
        j = Choice(1, n)
        
        // Ensure that each index in A is selected exactly once
        if used[j] == true then:
            Failure()       // Invalid permutation: duplicate index guessed
            
        used[j] = true      // Mark index j as used
        B[i] = A[j]         // Assign the chosen element to position B[i]
        
    // -------------------------------------------------------------
    // PHASE 2: Verification Phase (Deterministically verify sorted order)
    // -------------------------------------------------------------
    for i = 1 to n - 1 do:
        if B[i] > B[i + 1] then:
            Failure()       // Verification failed: array is not in non-decreasing order
            
    // -------------------------------------------------------------
    // PHASE 3: Terminal Acceptance
    // -------------------------------------------------------------
    Success()               // A valid, correctly sorted permutation was identified!
    return B[1..n]
```

---

#### 3. Rigorous Proof of Correctness

##### A. Invariant 1: $B$ is a Valid Permutation of $A$
- The array `used[1..n]` is initialized to `false`.
- The guessing loop executes exactly $n$ times ($i = 1, \dots, n$).
- In each step $i$, `Choice(1, n)` selects an index $j \in \{1, \dots, n\}$.
- If $j$ was already selected in an earlier iteration, `used[j] == true`, and the algorithm immediately invokes `Failure()`, terminating that branch.
- Therefore, in any branch that completes the first loop without invoking `Failure()`, the sequence of selected indices $\langle j_1, j_2, \dots, j_n \rangle$ constitutes a **bijection (permutation)** of $\{1, 2, \dots, n\}$.
- Consequently, the multiset of elements in $B$ is identical to the multiset of elements in $A$.

##### B. Invariant 2: $B$ is Sorted in Non-decreasing Order
- The verification loop checks every adjacent pair $B[i]$ and $B[i+1]$ for $1 \le i \le n - 1$.
- If $B[i] > B[i+1]$ for any $i$, the algorithm calls `Failure()`.
- Thus, a branch can reach `Success()` if and only if:
  $$B[1] \le B[2] \le \dots \le B[n]$$

##### C. Completeness (Existential Acceptance)
- For any input array $A[1 \dots n]$ of $n$ numbers, there exists at least one permutation of its indices $\pi \in S_n$ such that $A[\pi(1)] \le A[\pi(2)] \le \dots \le A[\pi(n)]$.
- The non-deterministic branching tree branches into $n^n$ total execution paths during Phase 1.
- Among these paths, exactly $n!$ paths correspond to valid permutations of $\{1, \dots, n\}$.
- At least one of these $n!$ permutation paths will guess the exact sorted permutation $\pi$.
- That specific branch will pass the verification loop without failure, invoke `Success()`, and return the sorted array $B$.
- Therefore, the non-deterministic algorithm correctly sorts any input array. $\blacksquare$

---

#### 4. Time Complexity Analysis

We evaluate the time complexity of the non-deterministic algorithm along the successful computational path:

##### Step-by-Step Operation Breakdown:
1. **Initialization**:
   - Initializing `used[1..n]` to `false`: takes $O(n)$ time.
   - Initializing array `B[1..n]`: takes $O(n)$ time.
2. **Guessing Phase (Loop $i = 1$ to $n$)**:
   - The loop iterates exactly $n$ times.
   - In each iteration:
     - `j = Choice(1, n)`: A non-deterministic choice operation takes $O(1)$ time in the non-deterministic Turing Machine model.
     - Array lookup `used[j]`: $O(1)$ time.
     - Assignment `used[j] = true`: $O(1)$ time.
     - Assignment `B[i] = A[j]`: $O(1)$ time.
   - Total time for the Guessing Phase:
     $$T_{\text{guess}}(n) = \sum_{i=1}^n O(1) = O(n)$$
3. **Verification Phase (Loop $i = 1$ to $n - 1$)**:
   - The loop iterates exactly $n - 1$ times.
   - In each iteration:
     - Comparison `B[i] > B[i + 1]`: takes $O(1)$ time.
   - Total time for the Verification Phase:
     $$T_{\text{verify}}(n) = \sum_{i=1}^{n-1} O(1) = O(n)$$
4. **Acceptance Phase**:
   - `Success()` and returning $B$: takes $O(1)$ time.

##### Overall Time Complexity:
Summing the execution times of all sequential stages:
$$T(n) = T_{\text{init}}(n) + T_{\text{guess}}(n) + T_{\text{verify}}(n) + T_{\text{accept}}(n)$$
$$T(n) = O(n) + O(n) + O(n) + O(1) = \mathbf{O(n)}$$

Thus, the non-deterministic algorithm sorts a list of $n$ numbers in **$\mathbf{O(n)}$ non-deterministic polynomial time**.

---

#### 5. Theoretical Insight: $O(n)$ Non-deterministic vs. $\Omega(n \log n)$ Deterministic

##### The Deterministic Lower Bound:
In the comparison-based deterministic computational model, any sorting algorithm can be modeled as a **binary decision tree**.
- For $n$ distinct elements, there are $n!$ possible permutations, requiring at least $n!$ distinct leaves in the tree.
- A binary tree with $l \ge n!$ leaves must have height:
  $$h \ge \lceil \log_2(n!) \rceil = \Omega(n \log n)$$
- Therefore, any deterministic comparison-based sorting algorithm requires at least $\Omega(n \log n)$ comparisons in the worst case.

##### Why Non-determinism Bypasses the $\Omega(n \log n)$ Bound:
- A deterministic machine must make a sequence of adaptive comparisons to narrow down $n!$ candidates to a single permutation, tracing a single path of length $\Omega(n \log n)$.
- A **non-deterministic machine** branches concurrently across all possibilities. It "guesses" the correct permutation in $n$ steps ($O(n)$ time) and only needs to verify sortedness with $n - 1$ adjacent comparisons ($O(n)$ time).
- This demonstrates the profound computational power of non-determinism: it transforms the exponential search space into a linear-time verification problem."""


sol_2021_q6a = r"""### Solution

---

#### 1. Formal Definitions & Computational Models

##### A. Turing Machine Formalization
In computational complexity theory, decision problems are formalized as membership problems in formal languages $L \subseteq \Sigma^*$. Complexity classes are defined by the resource bounds (time and space) of Turing machines that decide or verify them.

A Turing Machine $M$ is formally defined by the 7-tuple:
$$M = (Q, \Sigma, \Gamma, \delta, q_0, B, F)$$
where $Q$ is the finite set of states, $\Sigma$ is the input alphabet, $\Gamma$ is the tape alphabet ($\Sigma \subset \Gamma, B \in \Gamma$), $q_0 \in Q$ is the start state, $B \in \Gamma \setminus \Sigma$ is the blank symbol, and $F \subseteq Q$ is the set of accepting states.

The fundamental distinction lies in the **transition function $\delta$**:
- **Deterministic Turing Machine (DTM)**:
  $$\delta: Q \times \Gamma \to Q \times \Gamma \times \{L, R\}$$
  For every configuration, there is at most **one** valid next step.
- **Non-deterministic Turing Machine (NDTM)**:
  $$\delta: Q \times \Gamma \to \mathcal{P}(Q \times \Gamma \times \{L, R\})$$
  The machine may transition into a set of possible next steps, spawning multiple parallel computation paths.

##### B. Definitions of the Four Classes

1. **Class P (Polynomial Time)**:
   The set of languages decidable by a Deterministic Turing Machine in polynomial time:
   $$\text{P} = \bigcup_{k \ge 1} \text{DTIME}(n^k)$$
   where $n = |w|$ is the length of the input.

2. **Class NP (Non-deterministic Polynomial Time)**:
   Equivalently defined as:
   - The set of languages decidable by an NDTM in polynomial time:
     $$\text{NP} = \bigcup_{k \ge 1} \text{NTIME}(n^k)$$
   - The set of languages verifiable by a DTM verifier $V(w, c)$ in polynomial time with a certificate $c$ of length $|c| \le p(|w|)$ for some polynomial $p$.

3. **Class NP-Hard**:
   A language or computational problem $H$ is NP-hard if every language $L \in \text{NP}$ can be reduced to $H$ via a polynomial-time Karp reduction:
   $$H \text{ is NP-Hard} \iff \forall L \in \text{NP}, \quad L \le_p H$$
   - Problems in NP-hard need not belong to $\text{NP}$, need not be decision problems (e.g., optimization problems), and need not even be decidable (e.g., the Halting Problem).

4. **Class NP-Complete**:
   A language $C$ is NP-complete if it is both in $\text{NP}$ and is NP-hard:
   $$C \in \text{NP-Complete} \iff C \in \text{NP} \quad \text{and} \quad C \in \text{NP-Hard}$$
   In set-theoretic notation:
   $$\text{NP-Complete} = \text{NP} \cap \text{NP-Hard}$$

---

#### 2. Mathematical Set Relationships

##### Theorem 1: $\text{P} \subseteq \text{NP}$
*Proof*: Let $L \in \text{P}$. Then there exists a DTM $M$ that decides $L$ in time $O(n^k)$. A DTM is a special case of an NDTM where the transition function $\delta$ satisfies $|\delta(q, a)| \le 1$ for all $(q, a)$. Therefore, $M$ is also an NDTM deciding $L$ in time $O(n^k)$. Hence, $L \in \text{NP}$. $\blacksquare$

##### Theorem 2: $\text{NP-Complete} = \text{NP} \cap \text{NP-Hard}$
By definition, a problem belongs to $\text{NP-Complete}$ if and only if it satisfies both the polynomial verifiability condition ($C \in \text{NP}$) and the universal reduction condition ($\forall L \in \text{NP}, L \le_p C$).

##### Theorem 3: Impact on the Landscape
If any NP-complete problem $C$ is shown to be in $\text{P}$, then $\text{P} = \text{NP}$.
*Proof*: Let $L$ be an arbitrary language in $\text{NP}$. Since $C \in \text{NP-Complete}$, $L \le_p C$. If $C \in \text{P}$, we can decide $L$ in deterministic polynomial time by first computing the reduction $f(w)$ in polynomial time and then running the decider for $C$ in polynomial time. Thus $L \in \text{P}$, implying $\text{NP} \subseteq \text{P}$. Combined with $\text{P} \subseteq \text{NP}$, this yields $\text{P} = \text{NP}$. $\blacksquare$

---

#### 3. Topological Relations: The Two Scenarios

The exact topological relationship among these four classes depends on the resolution of the $\text{P} \stackrel{?}{=} \text{NP}$ conjecture:

##### Scenario 1: If $\text{P} \ne \text{NP}$ (The Standard Conjecture)
- $\text{P}$ is a strict subset of $\text{NP}$ ($\text{P} \subsetneq \text{NP}$).
- $\text{P} \cap \text{NP-Complete} = \emptyset$.
- **NP-Intermediate (NPI)**: By **Ladner's Theorem (1975)**, if $\text{P} \ne \text{NP}$, the class $\text{NP} \setminus (\text{P} \cup \text{NP-Complete})$ is non-empty. Problems in NPI are neither efficiently solvable nor NP-complete (e.g., Graph Isomorphism, Factoring).
- **$\text{NP-Hard} \setminus \text{NP}$**: Non-empty set containing optimization problems (TSP Optimization) and undecidable problems (Halting Problem).

```text
+-----------------------------------------------------------------------+
|                           NP-HARD PROBLEMS                            |
|                                                                       |
|   (e.g., Halting Problem, TSP Optimization, Max Clique Optimization)  |
|                                                                       |
|           +-----------------------------------------------+           |
|           |                   NP CLASS                    |           |
|           |                                               |           |
|           |   +---------------+       +---------------+   |           |
|           |   |       P       |       |  NP-COMPLETE  |   |           |
|           |   |  (Dijkstra,   |  NPI  |    (3-SAT,    |---+-----------+
|           |   |   MST, Sort)  |       |  Vertex Cover,|   |
|           |   |               |       |  Ham. Cycle)  |   |
|           |   +---------------+       +---------------+   |   NP-Hard
|           |                                               |   not in NP
|           +-----------------------------------------------+           |
+-----------------------------------------------------------------------+
```

```mermaid
flowchart TD
    subgraph NPHard["NP-Hard Problems"]
        subgraph NP["NP Class"]
            subgraph P["Class P"]
                P_ex["Dijkstra, Prim's, MergeSort"]
            end
            subgraph NPI["NP-Intermediate"]
                NPI_ex["Graph Isomorphism?"]
            end
            subgraph NPC["NP-Complete Class"]
                NPC_ex["3-SAT, Vertex Cover, Clique"]
            end
        end
        NPH_only["Halting Problem, TSP Optimization"]
    end
```

##### Scenario 2: If $\text{P} = \text{NP}$ (Theoretical Collapse)
- Every verifiable problem is solvable in deterministic polynomial time.
- $\text{P} = \text{NP} = \text{NP-Complete}$ (except for the trivial languages $\emptyset$ and $\Sigma^*$).
- $\text{NP-Hard}$ remains strictly larger, as it encompasses undecidable problems like the Halting Problem, which can never be in $\text{P}$.

```text
+-----------------------------------------------------------------------+
|                           NP-HARD PROBLEMS                            |
|                                                                       |
|   (e.g., Halting Problem, TSP Optimization)                           |
|                                                                       |
|           +-----------------------------------------------+           |
|           |                                               |           |
|           |              P = NP = NP-COMPLETE             |           |
|           |                                               |           |
|           |   (All decision problems in NP are solvable   |           |
|           |    in deterministic polynomial time)          |           |
|           |                                               |           |
|           +-----------------------------------------------+           |
+-----------------------------------------------------------------------+
```

```mermaid
flowchart TD
    subgraph NPHardCollapse["NP-Hard Problems"]
        subgraph PNPComplete["P = NP = NP-Complete"]
            AllDecidable["All decision problems in NP are solvable in polynomial time"]
        end
        UndecidableTM["Undecidable Problems (Halting Problem)"]
    end
```

---

#### 4. Comprehensive Comparison Matrix

| Property | Class P | Class NP | Class NP-Hard | Class NP-Complete |
| :--- | :--- | :--- | :--- | :--- |
| **Full Name** | Polynomial Time | Non-deterministic Polynomial Time | Non-deterministic Polynomial Hard | Non-deterministic Polynomial Complete |
| **Formal Definition** | $\bigcup_{k} \text{DTIME}(n^k)$ | $\bigcup_{k} \text{NTIME}(n^k)$ | $\{ H \mid \forall L \in \text{NP}, L \le_p H \}$ | $\text{NP} \cap \text{NP-Hard}$ |
| **Underlying Machine** | DTM | NDTM (or DTM verifier) | Any computational model | DTM verifier & NDTM |
| **Verification Time** | Polynomial: $O(n^k)$ | Polynomial: $O(n^k)$ | Not guaranteed to be in poly-time | Polynomial: $O(n^k)$ |
| **Deterministic Solution Time** | Polynomial: $O(n^k)$ | Exponential: $O(2^{n^c})$ (unless $\text{P}=\text{NP}$) | Exponential or Undecidable | Exponential: $O(2^{n^c})$ (unless $\text{P}=\text{NP}$) |
| **Problem Type** | Decision only | Decision only | Decision, Optimization, Undecidable | Decision only |
| **Belongs to NP?** | Always ($\text{P} \subseteq \text{NP}$) | Always | Not necessarily | Always |
| **Canonical Examples** | Linear Search, Shortest Path | Hamiltonian Path, 3-SAT | TSP Optimization, Halting Problem | 3-SAT, Vertex Cover, Clique |"""


sol_2021_q6b = r"""### Solution

---

#### 1. Mathematical Formulation of the Sum of Subset Problem
Let $S = \{w_1, w_2, \dots, w_n\}$ be a set of $n$ positive integers, and let $M$ be a target positive integer sum.

##### Decision Problem Statement:
Does there exist a subset $S' \subseteq S$ such that the sum of the elements in $S'$ equals exactly $M$?
$$\text{SUBSET-SUM} = \left\{ \langle S, M \rangle \;\middle|\; \exists S' \subseteq S \text{ such that } \sum_{w_i \in S'} w_i = M \right\}$$

##### Binary Vector Representation:
Any subset $S' \subseteq S$ can be uniquely represented by a binary selection vector:
$$x = (x_1, x_2, \dots, x_n) \in \{0, 1\}^n$$
where:
$$x_i = \begin{cases} 1 & \text{if } w_i \in S' \\ 0 & \text{if } w_i \notin S' \end{cases}$$
The subset sum condition is equivalent to:
$$\sum_{i=1}^n w_i \cdot x_i = M$$

---

#### 2. Non-deterministic Computational Primitives
We design the algorithm using the standard non-deterministic primitives:
1. `Choice(S)`: Non-deterministically chooses an element from a set $S$. Here, `Choice({0, 1})` guesses whether element $w_i$ is included ($1$) or excluded ($0$) in $O(1)$ non-deterministic time.
2. `Failure()`: Immediately halts and aborts the current computational branch as unsuccessful.
3. `Success()`: Certifies that a valid subset summing to $M$ has been successfully identified, accepting the input.

---

#### 3. Algorithm Formulation: Non-deterministic Subset Sum

##### Pseudocode
```text
Algorithm NonDeterministicSubsetSum(S, n, M):
    // Input:
    //   S[1..n]: Array of n positive integers
    //   n: Number of elements in S
    //   M: Target integer sum
    // Output:
    //   Accepts with selection vector x[1..n] if a valid subset exists; otherwise rejects.
    
    // -------------------------------------------------------------
    // PHASE 1: Guessing Phase (Non-deterministically construct subset vector)
    // -------------------------------------------------------------
    Initialize array x[1..n]
    
    for i = 1 to n do:
        // Non-deterministically choose whether to include S[i]
        x[i] = Choice({0, 1})
        
    // -------------------------------------------------------------
    // PHASE 2: Verification Phase (Deterministically compute sum & compare)
    // -------------------------------------------------------------
    current_sum = 0
    
    for i = 1 to n do:
        if x[i] == 1 then:
            current_sum = current_sum + S[i]
            
    // Check if the computed subset sum equals the target M
    if current_sum == M then:
        Success()           // Valid subset identified! Accept.
        return x[1..n]
    else:
        Failure()           // Sum does not equal M; prune this branch.
```

---

#### 4. Proof of Correctness

##### A. Soundness (No False Positives)
- Suppose the algorithm invokes `Success()`.
- This can occur if and only if the verification check `current_sum == M` evaluates to True.
- Since `current_sum` is computed as $\sum_{i=1}^n S[i] \cdot x_i$ with $x_i \in \{0, 1\}$, the subset $S' = \{ S[i] \mid x_i = 1 \}$ satisfies:
  $$\sum_{w \in S'} w = M$$
- Thus, the algorithm only accepts valid affirmative instances of the Subset Sum problem.

##### B. Completeness (Existential Acceptance)
- Suppose there exists a subset $S^* \subseteq S$ such that $\sum_{w \in S^*} w = M$.
- Define the binary vector $x^* = (x_1^*, \dots, x_n^*)$ where $x_i^* = 1$ if $S[i] \in S^*$ and $x_i^* = 0$ otherwise.
- In Phase 1, the algorithm generates a computation tree with $2^n$ distinct execution leaves, each corresponding to a unique binary vector $x \in \{0, 1\}^n$.
- One of these branches will non-deterministically execute the exact choice sequence $x[i] = x_i^*$ for all $1 \le i \le n$.
- On that branch, Phase 2 computes $\text{current\_sum} = \sum_{i=1}^n S[i] \cdot x_i^* = M$.
- The conditional statement `current_sum == M` evaluates to True, and the algorithm invokes `Success()`.
- Therefore, whenever a valid subset exists, the non-deterministic algorithm halts and accepts. $\blacksquare$

---

#### 5. Step-by-Step Time Complexity Analysis

We analyze the time required by the non-deterministic algorithm along the accepting computational path:

##### Step-by-Step Operation Breakdown:
1. **Array Allocation**:
   - Initializing vector $x[1 \dots n]$ takes $O(n)$ time.
2. **Guessing Phase**:
   - The loop runs for $i = 1, 2, \dots, n$ ($n$ iterations).
   - In each iteration:
     - `Choice({0, 1})`: Non-deterministic choice takes $O(1)$ time in the NDTM model.
     - Assignment $x[i] = \dots$: takes $O(1)$ time.
   - Total time for Phase 1:
     $$T_{\text{guess}}(n) = \sum_{i=1}^n O(1) = O(n)$$
3. **Verification Phase**:
   - Initializing `current_sum = 0`: takes $O(1)$ time.
   - The loop runs for $i = 1, 2, \dots, n$ ($n$ iterations).
   - In each iteration:
     - Conditional check `x[i] == 1`: takes $O(1)$ time.
     - Addition `current_sum = current_sum + S[i]`: takes $O(1)$ time (assuming standard word-RAM addition).
   - Total time for Phase 2:
     $$T_{\text{verify}}(n) = \sum_{i=1}^n O(1) = O(n)$$
4. **Final Equality Check & Acceptance**:
   - Comparison `current_sum == M`: takes $O(1)$ time.
   - Invocation of `Success()`: takes $O(1)$ time.

##### Total Non-deterministic Time Complexity:
Summing all sequential phases:
$$T(n) = T_{\text{init}}(n) + T_{\text{guess}}(n) + T_{\text{verify}}(n) + T_{\text{check}}(n)$$
$$T(n) = O(n) + O(n) + O(n) + O(1) = \mathbf{O(n)}$$

##### Conclusion:
The non-deterministic algorithm decides the Subset Sum problem in **$\mathbf{O(n)}$ non-deterministic polynomial time**.
Since $O(n)$ is a polynomial in the input size, this establishes the formal proof that:
$$\text{SUBSET-SUM} \in \mathbf{NP}$$

---

#### 6. Theoretical Contrast: Non-deterministic vs. Deterministic Complexity
- **Deterministic Complexity**:
  - The deterministic brute-force approach requires testing all $2^n$ subsets, yielding an exponential running time of $O(n \cdot 2^n)$.
  - The classical dynamic programming algorithm runs in $O(n \cdot M)$ time. However, this is **pseudo-polynomial**, because the input length of $M$ is $\lceil \log_2 M \rceil$ bits; when $M \approx 2^n$, $O(n \cdot M) = O(n \cdot 2^n)$, which is exponential.
- **Non-deterministic Complexity**:
  - By evaluating all $2^n$ binary vectors in parallel branches of depth $n$, the non-deterministic algorithm determines subset satisfiability in **strictly linear time $O(n)$**."""
