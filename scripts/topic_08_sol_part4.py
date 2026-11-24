# -*- coding: utf-8 -*-
"""Part 4 of Topic 08 Solutions: algo-2017-q7a, algo-2017-q7b, algo-2016-q5d"""

sol_2017_q7a = r"""### Solution

---

#### 1. Mathematical Preliminaries: Polynomial-Time Reductions
In computational complexity theory, problems are compared and classified according to their relative hardness via **polynomial-time Karp reductions** (denoted $\le_p$).

##### Definition of Polynomial-Time Reduction ($A \le_p B$):
Let $A$ and $B$ be two decision problems (formal languages over alphabet $\Sigma$). We say that $A$ is **polynomial-time reducible** to $B$ (written $A \le_p B$) if there exists a deterministic algorithm computing a function $f: \Sigma^* \to \Sigma^*$ such that:
1. $f$ runs in polynomial time: there exists a constant $k \ge 1$ such that $T_f(n) = O(n^k)$ where $n = |w|$.
2. For every input string $w \in \Sigma^*$:
   $$w \in A \iff f(w) \in B$$

##### Core Implications:
- The statement $A \le_p B$ formally establishes that **problem $B$ is at least as hard as problem $A$**, because an efficient polynomial-time algorithm for $B$ would immediately yield an efficient polynomial-time algorithm for $A$.
- Reductions are **transitive**: if $A \le_p B$ and $B \le_p C$, then $A \le_p C$.

---

#### 2. NP-Hard Problems

##### A. Formal Definition
A computational problem $H$ is classified as **NP-Hard** if every problem $L$ in the complexity class $\text{NP}$ can be reduced to $H$ in polynomial time:
$$H \text{ is NP-Hard} \iff \forall L \in \text{NP}, \quad L \le_p H$$

##### B. Key Characteristics
1. **Scope Beyond Decision Problems**: Unlike $\text{P}$ and $\text{NP}$ which strictly consist of decision problems ($\text{YES}/\text{NO}$ questions), NP-hard problems can be **optimization problems**, search problems, counting problems ($\#\text{P}$), or even **undecidable problems**.
2. **Membership in NP is NOT Required**: A problem can be NP-hard without belonging to $\text{NP}$ ($H \notin \text{NP}$). It may not be verifiable in polynomial time, and it may have no finite algorithm whatsoever.
3. **Computational Intractability**: If any NP-hard problem is ever solved in deterministic polynomial time, then every problem in $\text{NP}$ can be solved in deterministic polynomial time ($\text{P} = \text{NP}$).

##### C. Concrete Examples of NP-Hard Problems

###### Example 1: Traveling Salesperson Problem (TSP Optimization Version)
- **Problem Statement**: Given a complete undirected graph $G = (V, E)$ with non-negative edge costs $c(u, v)$, find a Hamiltonian tour (a simple cycle visiting every vertex once) that has the **minimum possible total edge cost**.
- **Why it is NP-Hard**: The decision version of TSP ("Does there exist a Hamiltonian tour of cost at most $K$?") is a well-known NP-complete problem. If we had an algorithm to compute the minimum tour, we could solve the decision version in $O(1)$ additional time by checking if $\text{Cost}(T_{\min}) \le K$. Thus, $\text{TSP}_{\text{decision}} \le_p \text{TSP}_{\text{optimization}}$.
- **Why it is NOT in NP**: The output is an ordered cycle of vertices and an optimal integer/real value, not a binary decision ($\text{YES} / \text{NO}$). Therefore, $\text{TSP}_{\text{opt}} \notin \text{NP}$.

###### Example 2: The Halting Problem ($H_{\text{TM}}$)
- **Problem Statement**: Given a description of a Turing Machine $M$ and an input string $w$, determine whether $M$ will eventually halt when executed on $w$:
  $$H_{\text{TM}} = \{ \langle M, w \rangle \mid M \text{ halts on } w \}$$
- **Why it is NP-Hard**: Any NP-complete problem (e.g., 3-SAT) can be reduced to $H_{\text{TM}}$ in polynomial time by constructing a Turing Machine $M_\phi$ that halts if and only if a satisfying truth assignment exists.
- **Why it is NOT in NP**: Alan Turing (1936) proved that $H_{\text{TM}}$ is **provably undecidable**. Because every problem in $\text{NP}$ is decidable (e.g., in deterministic exponential time $O(2^{n^c})$ by brute-force certificate search), $H_{\text{TM}}$ cannot belong to $\text{NP}$.

###### Example 3: Maximum Clique Size (Optimization Version)
- **Problem Statement**: Given an undirected graph $G = (V, E)$, determine the maximum cardinality $\omega(G) = \max \{ |V'| \mid V' \subseteq V \text{ is a clique} \}$.

---

#### 3. NP-Complete Problems

##### A. Formal Definition
A decision problem $C$ is **NP-Complete** if and only if it simultaneously satisfies two conditions:
1. **Polynomial-Time Verifiability ($C \in \text{NP}$)**: There exists a deterministic polynomial-time verifier algorithm $V(w, c)$ and a polynomial $p(n)$ such that $w \in C \iff \exists c$ with $|c| \le p(|w|)$ and $V(w, c) = \text{ACCEPT}$.
2. **Polynomial-Time Reducibility ($C \in \text{NP-Hard}$)**: Every problem in $\text{NP}$ is polynomial-time Karp-reducible to $C$ ($\forall L \in \text{NP}, L \le_p C$).

In set notation:
$$\text{NP-Complete} = \text{NP} \cap \text{NP-Hard}$$

##### B. Key Characteristics
1. **Decision Problems Only**: All NP-complete problems are decision problems with a binary output ($\text{YES}$ or $\text{NO}$).
2. **The Hardest in NP**: They represent the computational frontier of $\text{NP}$. If any single NP-complete problem can be solved in polynomial time, then $\text{P} = \text{NP}$.
3. **Equivalence**: All NP-complete problems can be reduced to one another in polynomial time; they are computationally equivalent up to polynomial transformations.

##### C. Concrete Examples of NP-Complete Problems

###### Example 1: Boolean 3-Satisfiability (3-SAT)
- **Problem Statement**: Given a Boolean formula $\phi$ in Conjunctive Normal Form where each clause contains exactly 3 literals:
  $$\phi = \bigwedge_{j=1}^m (l_{j,1} \lor l_{j,2} \lor l_{j,3})$$
  decide whether there exists a truth assignment to the variables that makes $\phi$ evaluate to True.
- **Membership in NP**: A candidate truth assignment $\tau \in \{0, 1\}^n$ serves as a certificate of size $n$. The verifier substitutes the values into the formula and evaluates all $m$ clauses in $O(m)$ deterministic polynomial time.
- **NP-Hardness**: Established via the Cook-Levin Theorem by reducing generic NDTM computations to SAT, and then reducing SAT to 3-SAT.

###### Example 2: Vertex Cover Problem (Decision Version)
- **Problem Statement**: Given an undirected graph $G = (V, E)$ and an integer $k \le |V|$, decide whether $G$ has a vertex cover of size at most $k$ (a subset $V' \subseteq V$ with $|V'| \le k$ such that every edge $(u, v) \in E$ has $u \in V'$ or $v \in V'$).
- **Membership in NP**: Given a candidate subset $V'$, checking that $|V'| \le k$ and verifying that every edge has at least one endpoint in $V'$ takes $O(|V| + |E|)$ deterministic linear time.
- **NP-Hardness**: Proved by Richard Karp (1972) via a polynomial-time reduction from 3-SAT ($\text{3-SAT} \le_p \text{VERTEX-COVER}$).

###### Example 3: Hamiltonian Cycle Problem (Decision Version)
- **Problem Statement**: Given a graph $G = (V, E)$, decide whether there exists a simple cycle that visits every vertex $v \in V$ exactly once.
- **Membership in NP**: Given a candidate sequence of vertices $\langle v_1, v_2, \dots, v_n, v_1 \rangle$, verifying that all vertices are distinct and that all edges $(v_i, v_{i+1}) \in E$ takes $O(|V| + |E|)$ deterministic polynomial time.
- **NP-Hardness**: Proved via reduction from Directed Hamiltonian Cycle or 3-SAT.

---

#### 4. Summary: Side-by-Side Comparison

| Feature | NP-Hard Problems | NP-Complete Problems |
| :--- | :--- | :--- |
| **Formal Definition** | $\forall L \in \text{NP}, \; L \le_p H$ | $C \in \text{NP} \quad \text{and} \quad \forall L \in \text{NP}, \; L \le_p C$ |
| **Membership in NP** | Not required (may lie outside $\text{NP}$) | Mandatory ($C \in \text{NP}$) |
| **Problem Category** | Decision, Optimization, Search, or Undecidable | Decision problems only |
| **Polynomial Verifiability** | Not guaranteed (undecidable problems cannot be verified) | Always verifiable in polynomial time with a certificate |
| **Canonical Examples** | TSP Optimization, Halting Problem, Max Clique Size | 3-SAT, Vertex Cover, Hamiltonian Cycle, Subset Sum |
| **Consequence if $T(n) = O(n^k)$** | Implies $\text{P} = \text{NP}$ (if $H$ is a decidable problem) | Immediately proves $\mathbf{P = NP}$ |"""


sol_2017_q7b = r"""### Solution

---

#### 1. Formal Statement to Justify
$$\text{\"All P problems are always NP\"} \quad \iff \quad \mathbf{P \subseteq NP}$$

This statement asserts that every decision problem that belongs to the complexity class $\text{P}$ (solvable in polynomial time by a deterministic algorithm) also belongs to the complexity class $\text{NP}$ (solvable in polynomial time by a non-deterministic algorithm, or verifiable in polynomial time by a deterministic algorithm).

We present two rigorous, complementary mathematical justifications:
1. **Justification 1**: Through the **Turing Machine Computational Model** (DTM vs. NDTM).
2. **Justification 2**: Through the **Certificate / Polynomial Verifier Model**.

---

#### 2. Justification 1: The Turing Machine Computational Model

##### A. Formal Definitions of DTM and NDTM
A standard Turing Machine is formally defined by the 7-tuple:
$$M = (Q, \Sigma, \Gamma, \delta, q_0, B, F)$$
The distinction between determinism and non-determinism lies exclusively in the **transition function $\delta$**:

1. **Deterministic Turing Machine (DTM)**:
   $$\delta_{\text{DTM}}: Q \times \Gamma \to Q \times \Gamma \times \{L, R\}$$
   For any current state $q \in Q$ and scanned tape symbol $a \in \Gamma$, the transition function returns **at most one** unique triplet $(p, b, D)$, specifying the next state $p \in Q$, the replacement symbol $b \in \Gamma$, and the head movement direction $D \in \{L, R\}$.

2. **Non-deterministic Turing Machine (NDTM)**:
   $$\delta_{\text{NDTM}}: Q \times \Gamma \to \mathcal{P}(Q \times \Gamma \times \{L, R\})$$
   where $\mathcal{P}(S)$ denotes the power set of $S$. The transition function returns a **finite set** of possible next transitions:
   $$\delta_{\text{NDTM}}(q, a) = \{ (p_1, b_1, D_1), (p_2, b_2, D_2), \dots, (p_k, b_k, D_k) \}$$

##### B. Mathematical Subsumption
- Notice that a Deterministic Turing Machine is mathematically a **special, degenerate case** of a Non-deterministic Turing Machine where the branching factor is restricted to at most $1$:
  $$|\delta_{\text{NDTM}}(q, a)| \le 1 \quad \forall (q, a) \in Q \times \Gamma$$
- That is, every DTM can be trivially viewed as an NDTM whose set of legal transitions at each step contains exactly one element.

##### C. Step-by-Step Derivation
1. Let $L$ be an arbitrary decision problem in $\text{P}$.
2. By definition of $\text{P}$, there exists a Deterministic Turing Machine $M_{\text{det}}$ that decides $L$ in deterministic polynomial time:
   $$T_{M_{\text{det}}}(n) = O(n^k) \quad \text{for some constant } k \ge 1$$
3. We can interpret the identical machine $M_{\text{det}}$ as an NDTM $M_{\text{non-det}}$.
4. For every input string $w \in \Sigma^*$ of length $n = |w|$:
   - Since $M_{\text{non-det}}$ has exactly one choice at each step, its computation tree consists of a single linear path with branching degree $1$.
   - The length of this computation path is identically $T_{M_{\text{det}}}(n) = O(n^k)$.
   - If $w \in L$, $M_{\text{non-det}}$ reaches an accepting state along its single computation path in $O(n^k)$ steps.
   - If $w \notin L$, $M_{\text{non-det}}$ halts in a rejecting state in $O(n^k)$ steps.
5. Therefore, $L$ is decided by an NDTM in polynomial time:
   $$L \in \bigcup_{k \ge 1} \text{NTIME}(n^k) = \text{NP}$$
6. Because $L$ was an arbitrary problem in $\text{P}$, this proves:
   $$\mathbf{P \subseteq NP} \quad \blacksquare$$

---

#### 3. Justification 2: The Certificate / Polynomial Verifier Model

##### A. Definition of Class NP via Polynomial-Time Verifiers
A language $L \subseteq \Sigma^*$ belongs to $\text{NP}$ if and only if there exists a deterministic polynomial-time algorithm $V$ (called a **verifier**) and a polynomial $p(n)$ such that:
$$w \in L \iff \exists c \in \Sigma^* \text{ with } |c| \le p(|w|) \text{ such that } V(w, c) = \text{ACCEPT}$$
where $c$ is a polynomial-sized string known as a **certificate** (or **witness**).

##### B. Constructing a Verifier for Any Problem in P
1. Let $L$ be an arbitrary language in $\text{P}$.
2. By definition of $\text{P}$, there exists a deterministic algorithm $\mathcal{A}$ that decides membership in $L$ in polynomial time:
   $$T_{\mathcal{A}}(n) \le c_0 \cdot n^d \quad \text{for constants } c_0 > 0, d \ge 1$$
3. We construct a verifier algorithm $V_L(w, c)$ for $L$:

```text
Algorithm V_L(w, c):
    // w: input instance
    // c: candidate certificate string (ignored!)
    
    // Step 1: Run the deterministic decider A on input w directly
    verdict = A(w)
    
    // Step 2: Return the verdict
    return verdict
```

##### C. Correctness and Time Complexity of the Verifier
1. **Running Time**:
   - The verifier $V_L(w, c)$ simply executes $\mathcal{A}(w)$.
   - The running time of $V_L$ is:
     $$T_{V_L}(|w|, |c|) = T_{\mathcal{A}}(|w|) \le c_0 \cdot |w|^d$$
   - Since $T_{V_L}$ depends solely on $|w|$ and is bounded by a polynomial in $|w|$, $V_L$ is a **deterministic polynomial-time verifier**.
2. **Completeness (If $w \in L$)**:
   - If $w \in L$, then $\mathcal{A}(w)$ accepts.
   - For the empty certificate $c = \epsilon$ (which satisfies $|\epsilon| = 0 \le p(|w|)$):
     $$V_L(w, \epsilon) = \mathcal{A}(w) = \text{ACCEPT}$$
   - Thus, there exists a certificate that causes $V_L$ to accept.
3. **Soundness (If $w \notin L$)**:
   - If $w \notin L$, then $\mathcal{A}(w)$ rejects.
   - For **every possible certificate** $c \in \Sigma^*$:
     $$V_L(w, c) = \mathcal{A}(w) = \text{REJECT}$$
   - No certificate can trick $V_L$ into accepting an invalid instance.

##### D. Conclusion
Because $V_L$ satisfies all formal requirements of an NP-verifier, $L \in \text{NP}$.
Since this holds for every $L \in \text{P}$, it establishes unconditionally that:
$$\mathbf{P \subseteq NP} \quad \blacksquare$$

---

#### 4. Context and Theoretical Significance

##### Why the Converse ($NP \subseteq P$) is NOT Trivial:
- Proving $\mathbf{P \subseteq NP}$ is mathematically elementary because determinism is a restriction of non-determinism, and having the power to solve a problem eliminates the need to rely on an external certificate.
- However, the converse proposition:
  $$\mathbf{NP \subseteq P} \quad \stackrel{?}{=} \quad \text{True}$$
  asks whether the ability to **verify** a solution in polynomial time implies the ability to **find** that solution in polynomial time.
- This is the essence of the $\text{P} \stackrel{?}{=} \text{NP}$ question. While $\text{P} \subseteq \text{NP}$ is a settled theorem, whether $\text{P} = \text{NP}$ or $\text{P} \subsetneq \text{NP}$ remains the foremost unsolved problem in theoretical computer science.

```text
+-----------------------------------------------------------+
|                          NP CLASS                         |
|   (Problems verifiable in deterministic polynomial time)  |
|                                                           |
|             +-------------------------------+             |
|             |            P CLASS            |             |
|             |                               |             |
|             |  (Problems solvable in        |             |
|             |   deterministic polynomial    |             |
|             |   time: Dijkstra, MST, Sort)  |             |
|             |                               |             |
|             +-------------------------------+             |
|                                                           |
+-----------------------------------------------------------+
               P is a PROVEN SUBSET of NP (P ⊆ NP)
```"""


sol_2016_q5d = r"""### Solution

---

#### 1. Overview of Computational Complexity Classes
In theoretical computer science, computational complexity classes categorize decision problems based on the amount of computational resources (specifically time) required to solve or verify them on formal computing machines (Turing Machines).

A **decision problem** is a problem whose answer for any valid input instance is either **YES** or **NO**, formally represented as a language $L \subseteq \Sigma^*$ of string encodings of affirmative instances.

---

#### 2. Detailed Definitions of the Four Fundamental Classes

##### A. Class P (Polynomial Time)
**Definition**: The class $\text{P}$ consists of all decision problems that can be decided by a **Deterministic Turing Machine (DTM)** within a number of steps bounded by a polynomial function of the input size $n = |w|$:
$$\text{P} = \bigcup_{k \ge 1} \text{DTIME}(n^k)$$

- **Core Meaning**: Problems in $\text{P}$ are **computationally tractable** or efficiently solvable. As input size $n$ grows, the execution time scales moderately ($O(n), O(n^2), O(n^3)$), making them practical to solve on real computers even for large datasets.
- **Representative Examples**:
  - *Shortest Path*: Finding the shortest path between two vertices in a graph (Dijkstra's algorithm: $O(V^2)$ or $O(E + V \log V)$).
  - *Minimum Spanning Tree*: Finding the MST of a weighted graph (Kruskal's or Prim's algorithm: $O(E \log V)$).
  - *Sorting & Searching*: Merge Sort ($O(n \log n)$), Binary Search ($O(\log n)$).
  - *Linear Programming*: Solvable in polynomial time via the Ellipsoid method or Interior Point methods.
  - *Primality Testing*: Determining if an $n$-bit integer is prime (AKS Primality Test: $\tilde{O}(\log^6 n)$).

---

##### B. Class NP (Non-deterministic Polynomial Time)
**Definition**: The class $\text{NP}$ can be formally defined in two equivalent ways:

1. **Non-deterministic Decider Formulation**:
   The set of languages decidable by a **Non-deterministic Turing Machine (NDTM)** in polynomial time:
   $$\text{NP} = \bigcup_{k \ge 1} \text{NTIME}(n^k)$$
   An NDTM can explore an exponential number of computational branches in parallel. If at least one branch leads to an accepting state within polynomial steps, the machine accepts.

2. **Deterministic Verifier Formulation (Certificate Model)**:
   A decision problem $L \in \text{NP}$ if and only if there exists a deterministic polynomial-time algorithm $V(w, c)$ (called a **verifier**) and a polynomial $p(n)$ such that:
   $$w \in L \iff \exists c \in \Sigma^* \text{ with } |c| \le p(|w|) \text{ such that } V(w, c) = \text{ACCEPT}$$
   The string $c$ is called a **certificate** or **witness**.

- **Core Meaning**: Problems in $\text{NP}$ are **efficiently verifiable**. Finding a solution from scratch may require exploring an astronomical search space ($O(2^n)$), but if someone hands you a candidate solution (certificate), you can verify its correctness in deterministic polynomial time.
- **Representative Examples**:
  - *Hamiltonian Path Problem*: Given a graph $G$, does there exist a simple path visiting all vertices? (Verification: Given a vertex sequence, check distinctness and edges in $O(V + E)$ time).
  - *Boolean Satisfiability (SAT)*: Given a Boolean formula, does there exist a truth assignment that makes it True?
  - *Subset Sum Problem*: Given a set of integers and target $M$, does a subset sum to $M$?
  - *Graph 3-Colorability*: Can graph vertices be colored with 3 colors without adjacent conflicts?

---

##### C. Class NP-Hard
**Definition**: A problem $H$ is **NP-Hard** if every problem $L$ in the class $\text{NP}$ can be reduced to $H$ via a polynomial-time Karp reduction:
$$H \text{ is NP-Hard} \iff \forall L \in \text{NP}, \quad L \le_p H$$
where $L \le_p H$ means there exists a deterministic polynomial-time function $f$ such that $w \in L \iff f(w) \in H$.

- **Core Meaning**: An NP-hard problem is **at least as hard as the hardest problems in NP**. If any NP-hard problem could be solved in polynomial time, then every problem in $\text{NP}$ could also be solved in polynomial time.
- **Key Distinctions**:
  - NP-hard problems **do not have to belong to NP**.
  - They are **not restricted to decision problems**; they encompass optimization problems (e.g., finding the absolute minimum cost tour).
  - They can even be **undecidable** (impossible for any computer to solve).
- **Representative Examples**:
  - *Traveling Salesperson Problem (TSP Optimization)*: Find the Hamiltonian tour with the absolute minimum total distance.
  - *The Halting Problem*: Determine whether an arbitrary program will halt on a given input (provably undecidable, yet NP-hard).
  - *Maximum Independent Set (Optimization)*: Find the largest independent set in a graph.

---

##### D. Class NP-Complete
**Definition**: A decision problem $C$ is **NP-Complete** if and only if it satisfies two conditions:
1. $C \in \text{NP}$ (it is a decision problem verifiable in polynomial time).
2. $C \in \text{NP-Hard}$ (every problem in $\text{NP}$ reduces to $C$ in polynomial time).

In set notation:
$$\text{NP-Complete} = \text{NP} \cap \text{NP-Hard}$$

- **Core Meaning**: NP-complete problems are the **hardest problems within the class NP**. They form a computationally equivalent core: discovering a deterministic polynomial-time algorithm for any single NP-complete problem immediately proves that $\mathbf{P = NP}$.
- **Representative Examples**:
  - *3-SAT*: Satisfiability of 3-CNF formulas (proved NP-complete by Cook and Levin).
  - *Vertex Cover (Decision)*: Does $G$ have a vertex cover of size $\le k$?
  - *Clique (Decision)*: Does $G$ contain a complete subgraph of size $\ge k$?
  - *0/1 Knapsack (Decision)*: Can we achieve total value $\ge V$ within weight budget $W$?

---

#### 3. Visualizing Relationships: Venn Diagrams

The structural relationship among these four classes depends on whether $\text{P} = \text{NP}$ or $\text{P} \ne \text{NP}$:

##### Case 1: If $\text{P} \ne \text{NP}$ (The Widely Believed Reality)
- $\text{P}$ is a strict subset of $\text{NP}$ ($\text{P} \subsetneq \text{NP}$).
- $\text{P}$ and $\text{NP-Complete}$ are completely disjoint ($\text{P} \cap \text{NP-Complete} = \emptyset$).
- NP-hard includes problems outside NP (optimization problems and undecidable problems).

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
|           |   | (Dijkstra,    |  NPI  |    (3-SAT,    |---+-----------+
|           |   |  MST, Sort)   |       |  Vertex Cover,|   |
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
            subgraph NPI["NP-Intermediate (NPI)"]
                NPI_ex["Graph Isomorphism?, Factoring?"]
            end
            subgraph NPC["NP-Complete Class (NP ∩ NP-Hard)"]
                NPC_ex["3-SAT, Vertex Cover, Clique"]
            end
        end
        NPH_only["Halting Problem, TSP Optimization"]
    end
```

##### Case 2: If $\text{P} = \text{NP}$ (The Theoretical Collapse)
- $\text{P} = \text{NP} = \text{NP-Complete}$ (except for trivial languages $\emptyset$ and $\Sigma^*$).
- NP-hard still remains broader because it contains undecidable problems like the Halting Problem.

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
|           |   (Every verifiable problem is solvable in    |           |
|           |    deterministic polynomial time)             |           |
|           |                                               |           |
|           +-----------------------------------------------+           |
+-----------------------------------------------------------------------+
```

---

#### 4. Master Comparative Summary Table

| Dimension | Class P | Class NP | Class NP-Hard | Class NP-Complete |
| :--- | :--- | :--- | :--- | :--- |
| **Formal Definition** | Solvable by DTM in $O(n^k)$ | Verifiable by DTM in $O(n^k)$ / Decidable by NDTM in $O(n^k)$ | $\forall L \in \text{NP}, \; L \le_p H$ | $\text{NP} \cap \text{NP-Hard}$ |
| **Computational Model** | Deterministic Turing Machine | Non-deterministic Turing Machine | Any computational model | DTM Verifier & NDTM |
| **Problem Types** | Decision problems only | Decision problems only | Decision, Optimization, Undecidable | Decision problems only |
| **Verification Time** | Polynomial: $O(n^k)$ | Polynomial: $O(n^k)$ | May not be verifiable in polynomial time | Polynomial: $O(n^k)$ |
| **Solution Time** | Polynomial: $O(n^k)$ | Believed Exponential: $O(2^{n^c})$ | Believed Exponential or Undecidable | Believed Exponential: $O(2^{n^c})$ |
| **Belongs to NP?** | Always ($\text{P} \subseteq \text{NP}$) | Always ($\text{NP} = \text{NP}$) | Not necessarily | Always ($\text{NPC} \subset \text{NP}$) |
| **Canonical Examples** | Linear Search, Dijkstra, MST | Hamiltonian Path, 3-SAT, Factoring | Halting Problem, TSP Optimization | 3-SAT, Vertex Cover, Clique, Subset Sum |"""
