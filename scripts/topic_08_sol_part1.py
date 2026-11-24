# -*- coding: utf-8 -*-
"""Part 1 of Topic 08 Solutions: algo-2024-q2a, algo-2023-q1c, algo-2023-q2d"""

sol_2024_q2a = r"""### Solution

---

#### 1. Formal Foundations & Computational Models
In theoretical computer science and computational complexity theory, decision problems are formalized as formal languages over a finite alphabet $\Sigma$. A language $L \subseteq \Sigma^*$ represents the set of all string encodings of "YES" instances of a decision problem. The classification of decision problems into complexity classes is grounded in the formal model of the **Turing Machine (TM)**.

##### A. Formal 7-Tuple Definition of a Turing Machine
A Turing Machine $M$ is mathematically defined as a 7-tuple:
$$M = (Q, \Sigma, \Gamma, \delta, q_0, B, F)$$
where:
1. $Q$ is a finite, non-empty set of **states**.
2. $\Sigma$ is a finite **input alphabet** not containing the blank symbol $B$ (i.e., $B \notin \Sigma$).
3. $\Gamma$ is a finite **tape alphabet** such that $\Sigma \subset \Gamma$ and $B \in \Gamma$.
4. $\delta$ is the **transition function**:
   - For a **Deterministic Turing Machine (DTM)**:
     $$\delta: Q \times \Gamma \to Q \times \Gamma \times \{L, R\}$$
     where at each step, given current state $q \in Q$ and scanned tape symbol $a \in \Gamma$, the machine uniquely transitions to a new state $p \in Q$, overwrites the tape cell with symbol $b \in \Gamma$, and moves the read/write head one cell Left ($L$) or Right ($R$).
   - For a **Non-deterministic Turing Machine (NDTM)**:
     $$\delta: Q \times \Gamma \to \mathcal{P}(Q \times \Gamma \times \{L, R\})$$
     where $\mathcal{P}(S)$ denotes the power set of $S$. The machine may possess multiple valid choices (branches) for a given state-symbol configuration.
5. $q_0 \in Q$ is the **initial (start) state**.
6. $B \in \Gamma$ is the designated **blank symbol**.
7. $F \subseteq Q$ is the set of **final (accepting) states**.

##### B. Instantaneous Descriptions (IDs) and Computations
An **Instantaneous Description (ID)** of a Turing Machine completely captures its configuration at any discrete time step $t$. Formally, an ID is represented as a string:
$$\alpha_1 q \alpha_2$$
where:
- $q \in Q$ represents the current internal state.
- $\alpha_1, \alpha_2 \in \Gamma^*$ represent the non-blank contents of the tape.
- The read/write head is currently scanning the first symbol of $\alpha_2$.

The transition from one configuration to the next is denoted by the move relation $\vdash_M$. The reflexive-transitive closure $\vdash_M^*$ denotes a computation path of zero or more steps.
- An **NDTM accepts** an input string $w \in \Sigma^*$ if there exists **at least one** computation sequence leading from the initial configuration $q_0 w$ to an accepting configuration $\alpha_1 q_f \alpha_2$ with $q_f \in F$:
  $$q_0 w \vdash_M^* \alpha_1 q_f \alpha_2 \quad \text{where } q_f \in F$$

---

#### 2. Rigorous Definitions of P, NP, NP-Hard, and NP-Complete

##### A. Class P (Polynomial Time)
**Definition**: The complexity class $\text{P}$ consists of all decision problems (languages) that can be decided by a Deterministic Turing Machine (DTM) in polynomial time relative to the input length $n = |w|$:
$$\text{P} = \bigcup_{k \ge 1} \text{DTIME}(n^k)$$
- **Characteristics**: Problems in $\text{P}$ are considered **computationally tractable** or efficiently solvable.
- **Examples**: Shortest Path (Dijkstra/Bellman-Ford), Minimum Spanning Tree (Kruskal/Prim), Linear Programming, Maximum Flow, Sorting, and Primality Testing (AKS algorithm).

##### B. Class NP (Non-deterministic Polynomial Time)
The class $\text{NP}$ can be formally defined through two equivalent computational formulations:

1. **Definition via Non-deterministic Turing Machine (NDTM)**:
   $$\text{NP} = \bigcup_{k \ge 1} \text{NTIME}(n^k)$$
   A language $L \in \text{NP}$ if there exists an NDTM $M$ and a polynomial $p(n)$ such that for every $w \in L$, $M$ accepts $w$ along at least one branch of its computation tree in at most $p(|w|)$ steps.

2. **Definition via Deterministic Polynomial-Time Verifier (Certificate Formulation)**:
   A language $L \in \text{NP}$ if and only if there exists a deterministic polynomial-time algorithm $V$ (called a **verifier**) and a polynomial $q(n)$ such that:
   $$w \in L \iff \exists c \in \Sigma^* \text{ with } |c| \le q(|w|) \text{ such that } V(w, c) = \text{ACCEPT}$$
   The string $c$ is known as a **certificate** (or **witness**).
- **Intuition**: While finding a solution may take exponential time by exploring all branches, verifying a candidate solution (certificate) requires only polynomial time.
- **Examples**: Hamiltonian Cycle, 3-SAT, Traveling Salesperson (Decision), Graph 3-Coloring, Subset Sum, and Integer Factorization.

##### C. Class NP-Hard
**Definition**: A problem $H$ (which may be a decision, optimization, or search problem, or even undecidable) is **NP-hard** if every problem $L \in \text{NP}$ can be reduced to $H$ via a polynomial-time reduction:
$$\forall L \in \text{NP}, \quad L \le_p H$$
- **Polynomial-Time Karp Reduction ($L \le_p H$)**: There exists a function $f: \Sigma^* \to \Sigma^*$ computable by a DTM in polynomial time such that:
  $$w \in L \iff f(w) \in H$$
- **Significance**: An NP-hard problem is **at least as hard as the hardest problems in NP**.
- **Important Note**: An NP-hard problem **does not need to belong to NP**. It does not need to be a decision problem, nor does it even need to be computable (decidable).
- **Examples**: Halting Problem (undecidable), Traveling Salesperson Optimization Problem, Maximum Independent Set Optimization Problem.

##### D. Class NP-Complete
**Definition**: A problem $C$ is **NP-Complete** if and only if it satisfies two mandatory criteria:
1. $C \in \text{NP}$ ($C$ is a decision problem verifiable in polynomial time).
2. $C \in \text{NP-Hard}$ ($\forall L \in \text{NP}, \; L \le_p C$).

In set-theoretic notation:
$$\text{NP-Complete} = \text{NP} \cap \text{NP-Hard}$$
- **Significance**: NP-complete problems represent the **hardest problems within the class NP**. If a deterministic polynomial-time algorithm is ever found for any single NP-complete problem, then every problem in NP can be solved in deterministic polynomial time ($\text{P} = \text{NP}$).
- **Examples**: Boolean Satisfiability (SAT, 3-SAT), Vertex Cover (Decision), Hamiltonian Cycle, Clique (Decision), Subset Sum.

---

#### 3. Interrelationships Among the Complexity Classes

##### A. Fundamental Inclusions and Identities
1. **$\text{P} \subseteq \text{NP}$**: Every problem solvable deterministically in polynomial time is trivially verifiable in polynomial time (the verifier can ignore the certificate and solve the problem directly using the polynomial-time decider).
2. **$\text{NP-Complete} = \text{NP} \cap \text{NP-Hard}$**: By definition, NP-complete problems are the exact intersection of NP and NP-hard problems.
3. **$\text{NP-Complete} \subseteq \text{NP}$** and **$\text{NP-Complete} \subseteq \text{NP-Hard}$**.

The global structure depends entirely on whether $\text{P} = \text{NP}$ or $\text{P} \ne \text{NP}$:

##### Case 1: If $\text{P} \ne \text{NP}$ (Widely Accepted Conjecture)
- $\text{P}$ is a strict subset of $\text{NP}$ ($\text{P} \subsetneq \text{NP}$).
- $\text{P} \cap \text{NP-Complete} = \emptyset$ (no NP-complete problem can be solved in deterministic polynomial time).
- **Ladner's Theorem (1975)**: If $\text{P} \ne \text{NP}$, there exist problems in $\text{NP}$ that are neither in $\text{P}$ nor $\text{NP-Complete}$. These are known as **NP-Intermediate (NPI)** problems (candidate problems include Graph Isomorphism and Integer Factorization).
- $\text{NP-Hard} \setminus \text{NP} \ne \emptyset$ contains problems that are at least as hard as NP but not in NP (e.g., optimization problems and the undecidable Halting Problem).

```text
========================================================================
                      CASE 1: P != NP (CONJECTURED)
========================================================================

   +---------------------------------------------------------------+
   |                        NP-HARD PROBLEMS                       |
   |                                                               |
   |  (e.g., Halting Problem, TSP Optimization, Max Clique Size)   |
   |                                                               |
   |         +-------------------------------------------+         |
   |         |                 NP CLASS                  |         |
   |         |                                           |         |
   |         |   +-------------+       +-------------+   |         |
   |         |   |      P      |       | NP-COMPLETE |   |         |
   |         |   | (Dijkstra,  |  NPI  |  (3-SAT,    |---+---------+
   |         |   |  MST, Sort) |       |  Clique,    |   |
   |         |   |             |       |  Vertex-    |   |
   |         |   +-------------+       |   Cover)    |   |
   |         |                         +-------------+   |
   |         +-------------------------------------------+
   +---------------------------------------------------------------+
```

```mermaid
flowchart TD
    subgraph NPHard["NP-Hard Problems (At least as hard as NP)"]
        subgraph NP["NP Class (Polynomial-time Verifiable)"]
            subgraph P["Class P (Solvable in Poly-time)"]
                P1["Shortest Path, MST, Sorting"]
            end
            subgraph NPI["NP-Intermediate (Ladner's)"]
                NPI1["Graph Isomorphism?, Factoring?"]
            end
            subgraph NPC["NP-Complete Class (NP ∩ NP-Hard)"]
                NPC1["3-SAT, Vertex Cover, Hamiltonian Cycle"]
            end
        end
        NPH1["TSP Optimization, Halting Problem (Undecidable)"]
    end
```

##### Case 2: If $\text{P} = \text{NP}$ (The Theoretical Collapse)
- Every problem in $\text{NP}$ becomes solvable in deterministic polynomial time.
- Consequently, $\text{P} = \text{NP} = \text{NP-Complete}$ (except for trivial languages $\emptyset$ and $\Sigma^*$).
- $\text{NP-Hard}$ remains a broader class containing undecidable and optimization problems.

```text
========================================================================
                      CASE 2: P = NP (THEORETICAL)
========================================================================

   +---------------------------------------------------------------+
   |                        NP-HARD PROBLEMS                       |
   |                                                               |
   |  (e.g., Halting Problem, TSP Optimization)                    |
   |                                                               |
   |         +-------------------------------------------+         |
   |         |                                           |         |
   |         |          P = NP = NP-COMPLETE             |         |
   |         |                                           |         |
   |         |  (Every verifiable problem is solvable    |         |
   |         |   in deterministic polynomial time)       |         |
   |         |                                           |         |
   |         +-------------------------------------------+         |
   +---------------------------------------------------------------+
```

```mermaid
flowchart TD
    subgraph NPHard2["NP-Hard Problems"]
        subgraph PNPCollapse["P = NP = NP-Complete (Complete Collapse)"]
            AllProblems["All Decision Problems in NP are in P and NP-Complete"]
        end
        Undecidable["Undecidable Problems (Halting Problem, etc.)"]
    end
```

##### B. Comprehensive Comparative Table
| Dimension | Class P | Class NP | Class NP-Hard | Class NP-Complete |
| :--- | :--- | :--- | :--- | :--- |
| **Formal Definition** | Solvable by DTM in $O(n^k)$ | Verifiable by DTM in $O(n^k)$, or solvable by NDTM in $O(n^k)$ | $\forall L \in \text{NP}, L \le_p H$ | Both in $\text{NP}$ and $\text{NP-Hard}$ |
| **Problem Type** | Decision problems only | Decision problems only | Decision, Optimization, or Undecidable | Decision problems only |
| **Verification Time** | Deterministic polynomial time | Deterministic polynomial time | Not necessarily verifiable in polynomial time | Deterministic polynomial time |
| **Solution Time** | Deterministic polynomial time | Unknown (believed exponential) | Unknown (believed exponential or undecidable) | Unknown (believed exponential) |
| **Membership in NP** | Always ($\text{P} \subseteq \text{NP}$) | Always ($\text{NP} = \text{NP}$) | Not required (can be outside $\text{NP}$) | Always ($\text{NPC} \subset \text{NP}$) |
| **Representative Examples** | Merge Sort, Dijkstra's algorithm | Hamiltonian Path, Integer Factorization | Halting Problem, TSP Optimization | 3-SAT, Vertex Cover, Clique |

---

#### 4. Why Boolean Satisfiability (SAT) is Fundamental in NP-Completeness

##### A. Historical Milestone: The Cook-Levin Theorem (1971–1973)
Before 1971, computer scientists observed that hundreds of combinatorial problems appeared intractable, but there was no mathematical proof that they shared an underlying computational barrier.

In 1971, **Stephen Cook** published his seminal paper *"The Complexity of Theorem-Proving Procedures"*, and independently in 1973, **Leonid Levin** in the USSR proved the same result. The **Cook-Levin Theorem** established that:
$$\text{The Boolean Satisfiability Problem (SAT) is NP-Complete.}$$
Stephen Cook was awarded the **ACM A.M. Turing Award** in 1982 for this foundational breakthrough.

##### B. The Foundational Challenge of the First NP-Complete Problem
To prove that a target problem $B$ is NP-complete, the standard technique is a **reduction**:
1. Show $B \in \text{NP}$.
2. Choose an *already known* NP-complete problem $A$, and demonstrate a polynomial-time reduction $A \le_p B$.
   By transitivity, since all $L \in \text{NP}$ reduce to $A$ ($L \le_p A$) and $A \le_p B$, it follows that $L \le_p B$, proving $B$ is NP-hard.

**The Catch**: This standard reduction chain requires at least **one pre-existing NP-complete problem** to serve as the root. For the very first problem, no prior NP-complete problem existed. Cook and Levin had to prove from **first principles** that **every conceivable problem in NP directly reduces to SAT**:
$$\forall L \in \text{NP}, \quad L \le_p \text{SAT}$$

##### C. The Generic NDTM Computation Tableau Encoding
The Cook-Levin proof demonstrates how an arbitrary computation of an arbitrary polynomial-time Non-deterministic Turing Machine can be mechanically compiled into a Boolean formula in Conjunctive Normal Form (CNF).

Let $L$ be an arbitrary language in $\text{NP}$. Then there exists an NDTM $M = (Q, \Sigma, \Gamma, \delta, q_0, B, F)$ that decides $L$ in time $p(n)$ for some polynomial $p(n)$, where $n = |w|$ is the length of the input string $w$.

Since $M$ runs for at most $p(n)$ steps:
- The read/write head can visit at most $p(n)$ tape cells.
- The tape contents, head position, and state across all time steps $t \in \{0, 1, \dots, p(n)\}$ can be laid out as a **computation tableau** of size $(p(n) + 1) \times (2p(n) + 1)$.

```text
Time (t) \ Tape (j)   -p(n)  ...   -1     0      1     ...   p(n)
------------------------------------------------------------------
t = 0 (Init)            B    ...    B    [q0]    w1    ...    B
t = 1                   B    ...    B     a     [q1]   ...    B
...
t = p(n) (Final)        B    ...   s_k   s_m    [q_acc]...    B
```

Cook defined three families of Boolean variables:
1. $T_{i, j, s} = \text{True} \iff$ cell $j$ contains symbol $s \in \Gamma$ at time step $i$.
2. $H_{i, j} = \text{True} \iff$ the read/write head is at cell $j$ at time step $i$.
3. $S_{i, q} = \text{True} \iff$ the machine $M$ is in state $q \in Q$ at time step $i$.

The total number of variables is bounded by $O(p(n)^2 \cdot |\Gamma| + p(n)^2 + p(n) \cdot |Q|) = O(p(n)^2)$, which is polynomial in $n$.

Cook constructed a CNF Boolean formula $\phi_{M, w}$ formed by the conjunction of six logical constraints:
$$\phi_{M, w} = \phi_{\text{cell}} \land \phi_{\text{state}} \land \phi_{\text{head}} \land \phi_{\text{init}} \land \phi_{\text{trans}} \land \phi_{\text{accept}}$$

1. **Cell Uniqueness ($\phi_{\text{cell}}$)**: Every tape cell contains at least one symbol and at most one symbol from $\Gamma$ at time $i$:
   $$\phi_{\text{cell}} = \bigwedge_{i=0}^{p(n)} \bigwedge_{j=-p(n)}^{p(n)} \left[ \left( \bigvee_{s \in \Gamma} T_{i, j, s} \right) \land \bigwedge_{s \ne s'} (\neg T_{i, j, s} \lor \neg T_{i, j, s'}) \right]$$
2. **State Uniqueness ($\phi_{\text{state}}$)**: The machine is in exactly one state $q \in Q$ at each step $i$:
   $$\phi_{\text{state}} = \bigwedge_{i=0}^{p(n)} \left[ \left( \bigvee_{q \in Q} S_{i, q} \right) \land \bigwedge_{q \ne q'} (\neg S_{i, q} \lor \neg S_{i, q'}) \right]$$
3. **Head Position Uniqueness ($\phi_{\text{head}}$)**: The head is located at exactly one tape position $j$ at each step $i$:
   $$\phi_{\text{head}} = \bigwedge_{i=0}^{p(n)} \left[ \left( \bigvee_{j=-p(n)}^{p(n)} H_{i, j} \right) \land \bigwedge_{j \ne j'} (\neg H_{i, j} \lor \neg H_{i, j'}) \right]$$
4. **Initial Configuration ($\phi_{\text{init}}$)**: At time $i = 0$, the state is $q_0$, the head is at cell $0$, the tape contains the input $w = w_1 w_2 \dots w_n$, and all other cells contain the blank symbol $B$:
   $$\phi_{\text{init}} = S_{0, q_0} \land H_{0, 0} \land \bigwedge_{j=1}^n T_{0, j, w_j} \land \bigwedge_{j \notin \{1, \dots, n\}} T_{0, j, B}$$
5. **Valid Transitions ($\phi_{\text{trans}}$)**: The contents of cell $j$ at time $i+1$ depend solely on the contents of cells $j-1, j, j+1$ and the head position/state at time $i$. A local $2 \times 3$ window completely determines the valid evolution according to the transition relation $\delta$. Every invalid transition window is forbidden by adding clauses that evaluate to False on invalid transitions.
6. **Acceptance Condition ($\phi_{\text{accept}}$)**: The machine must enter an accepting state $q_f \in F$ at or before time step $p(n)$:
   $$\phi_{\text{accept}} = \bigvee_{i=0}^{p(n)} \bigvee_{q_f \in F} S_{i, q_f}$$

##### D. Correctness and Polynomial Construction
- **Polynomial Size**: The formula $\phi_{M, w}$ has $O(p(n)^2)$ clauses, each of constant length. The reduction algorithm constructs $\phi_{M, w}$ in deterministic polynomial time $O(p(n)^2)$.
- **Equivalence**: 
  $$\phi_{M, w} \text{ is satisfiable} \iff \exists \text{ an accepting computation path for } M \text{ on } w \iff w \in L$$
  Since this generic reduction holds for **every** language $L \in \text{NP}$, SAT is **NP-hard**.
- Because evaluating a truth assignment takes linear time, $\text{SAT} \in \text{NP}$. Thus, **SAT is NP-complete**.

##### E. The Root of Karp's Reduction Tree
Once Cook proved SAT was NP-complete, **Richard Karp (1972)** published his landmark paper *"Reducibility Among Combinatorial Problems"*, demonstrating that 21 classic, diverse computational problems are NP-complete by reducing from SAT (and 3-SAT):

```text
                             SAT (Cook-Levin, 1971)
                                      |
                                    3-SAT
                                   /  |  \
                    +-------------+   |   +-------------+
                    |                 |                 |
                  CLIQUE         3-COLORING        SUBSET SUM
                    |                                   |
               VERTEX COVER                         0/1 KNAPSACK
                    |
            HAMILTONIAN CYCLE
                    |
                   TSP
```

##### Conclusion
SAT is fundamental because:
1. It broke the circularity barrier by establishing the **first NP-complete problem** through direct encoding of Turing machine physics.
2. It proved that **computational logic is universal**: verifying a solution to any combinatorial puzzle is mathematically identical to checking the satisfiability of a Boolean circuit/formula.
3. It serves as the **ancestral root** of the entire reduction network from which thousands of NP-complete problems are classified."""


sol_2023_q1c = r"""### Solution

---

#### 1. Mathematical Foundation: Polynomial-Time Reductions
To formally define NP-hard and NP-complete problems, we first define the concept of a **polynomial-time Karp reduction** (also known as a polynomial-time many-one reduction).

##### Formal Definition:
Let $A \subseteq \Sigma^*$ and $B \subseteq \Gamma^*$ be two decision problems (languages). We say that $A$ is **polynomial-time reducible** to $B$, denoted:
$$A \le_p B$$
if there exists a function $f: \Sigma^* \to \Gamma^*$ such that:
1. $f$ is computable by a deterministic Turing machine in polynomial time relative to input length $n = |w|$ (i.e., time $O(n^k)$ for some constant $k \ge 1$).
2. For all strings $w \in \Sigma^*$:
   $$w \in A \iff f(w) \in B$$

```text
Instance w of A ----[ Polynomial Reduction f ]----> Instance f(w) of B
                           O(n^k)                          |
                                                           v
Decision for A(w) <======== SAME VERDICT <========= Decision for B(f(w))
```

##### Transitivity Property:
Polynomial-time reductions are transitive:
$$\text{If } A \le_p B \quad \text{and} \quad B \le_p C, \quad \text{then } A \le_p C$$
This ensures that hardness propagates through reduction chains.

---

#### 2. NP-Hard Problems

##### A. Formal Definition
A computational problem $H$ is **NP-hard** if every problem $L$ in the complexity class $\text{NP}$ can be reduced to $H$ in polynomial time:
$$H \text{ is NP-Hard} \iff \forall L \in \text{NP}, \quad L \le_p H$$

##### B. Core Characteristics of NP-Hard Problems
1. **At Least as Hard as NP**: An algorithm capable of solving $H$ in polynomial time could be used as a subroutine to solve *every* problem in $\text{NP}$ in polynomial time.
2. **Not Restricted to Decision Problems**: NP-hard problems can be **optimization problems**, search problems, or counting problems.
3. **Need Not Belong to NP**: An NP-hard problem does not need to have polynomial-time verifiable solutions, nor does it even need to be computable (decidable).

##### C. Concrete Examples of NP-Hard Problems

###### Example 1: Traveling Salesperson Problem (TSP Optimization Version)
- **Problem Statement**: Given a complete undirected graph $G = (V, E)$ with non-negative edge costs $c(u, v)$ for each edge $(u, v) \in E$, find a simple cycle that visits every vertex in $V$ exactly once (a Hamiltonian tour) and has the **minimum possible total cost**:
  $$\min \sum_{i=1}^{n-1} c(v_i, v_{i+1}) + c(v_n, v_1)$$
- **Why it is NP-Hard**: The decision version of TSP ("Does there exist a tour with cost at most $K$?") is NP-complete. We can solve the decision version by solving the optimization version and comparing the minimum tour cost to $K$. Thus, $\text{TSP}_{\text{decision}} \le_p \text{TSP}_{\text{opt}}$.
- **Why it is NOT in NP**: The output of TSP Optimization is a minimum-weight tour and its real-valued cost, not a simple binary decision ($\text{YES} / \text{NO}$). Since $\text{NP}$ is strictly defined as a class of decision problems, $\text{TSP}_{\text{opt}} \notin \text{NP}$.

###### Example 2: The Halting Problem ($H_{\text{TM}}$)
- **Problem Statement**: Given the string encoding of a Turing Machine $M$ and an input string $w$, determine whether $M$ will eventually halt when run on $w$:
  $$H_{\text{TM}} = \{ \langle M, w \rangle \mid M \text{ is a TM and } M \text{ halts on input } w \}$$
- **Why it is NP-Hard**: We can reduce any NP-complete problem, such as 3-SAT, to $H_{\text{TM}}$. Given a 3-CNF formula $\phi$, construct a Turing Machine $M_\phi$ that iterates through all $2^n$ possible truth assignments. If it finds an assignment that satisfies $\phi$, $M_\phi$ halts; otherwise, it enters an infinite loop. Thus:
  $$\phi \in \text{3-SAT} \iff M_\phi \text{ halts on } \epsilon \iff \langle M_\phi, \epsilon \rangle \in H_{\text{TM}}$$
  Since this reduction takes polynomial time, $H_{\text{TM}}$ is **NP-hard**.
- **Why it is NOT in NP**: The Halting Problem was proven by Alan Turing (1936) to be **undecidable**. Because every problem in $\text{NP}$ is decidable (decidable deterministically in exponential time $O(2^{p(n)})$ by brute-force certificate search), $H_{\text{TM}} \notin \text{NP}$.

###### Example 3: Maximum Clique Size (Optimization Version)
- **Problem Statement**: Given an undirected graph $G = (V, E)$, find the maximum integer $k$ such that $G$ contains a complete subgraph of $k$ vertices. This is an optimization problem and is NP-hard.

---

#### 3. NP-Complete Problems

##### A. Formal Definition
A decision problem $C$ is **NP-Complete** if and only if it satisfies both of the following conditions:
1. **$C \in \text{NP}$**: $C$ can be verified by a deterministic Turing machine in polynomial time when supplied with a polynomial-sized certificate.
2. **$C \text{ is NP-Hard}$**: Every problem $L \in \text{NP}$ is polynomial-time reducible to $C$ ($L \le_p C$).

In set-theoretic notation:
$$\text{NP-Complete} = \text{NP} \cap \text{NP-Hard}$$

##### B. Core Characteristics of NP-Complete Problems
1. **Decision Problems Only**: Every NP-complete problem requires a binary answer ($\text{YES}$ or $\text{NO}$).
2. **Asymmetry of Solving vs. Verifying**: Finding a solution requires searching through an exponential solution space, but checking a provided solution requires only polynomial time.
3. **The Equivalence Property**: All NP-complete problems are computationally equivalent up to polynomial factors. Finding a polynomial-time algorithm for any one of them immediately implies a polynomial-time algorithm for all of them ($\text{P} = \text{NP}$).

##### C. Concrete Examples of NP-Complete Problems

###### Example 1: 3-Conjunctive Normal Form Satisfiability (3-SAT)
- **Problem Statement**: Given a Boolean formula $\phi$ in 3-CNF consisting of $m$ clauses over $n$ Boolean variables $x_1, x_2, \dots, x_n$:
  $$\phi = C_1 \land C_2 \land \dots \land C_m \quad \text{where each } C_j = (l_{j,1} \lor l_{j,2} \lor l_{j,3})$$
  and each literal $l_{j,k} \in \{x_i, \neg x_i\}$, decide whether there exists a truth assignment $\tau: \{x_1, \dots, x_n\} \to \{\text{True}, \text{False}\}$ such that $\phi$ evaluates to True.
- **Proof of Membership in NP**:
  - *Certificate*: An assignment of truth values to the $n$ variables, e.g., $\tau = (x_1 = 1, x_2 = 0, \dots, x_n = 1)$. Length $|c| = n$ bits (polynomial).
  - *Verifier*: Substitute the truth values into $\phi$ and evaluate each clause. Evaluating $m$ clauses takes $O(m)$ time, which is strictly polynomial.
- **Proof of NP-Hardness**: Cook and Levin proved that generic NDTM computation histories reduce to SAT, and SAT easily reduces to 3-SAT via clause-splitting in polynomial time.

###### Example 2: Vertex Cover Problem (Decision Version)
- **Problem Statement**: Given an undirected graph $G = (V, E)$ and an integer $k \le |V|$, decide whether there exists a subset of vertices $V' \subseteq V$ of size $|V'| \le k$ such that for every edge $(u, v) \in E$, at least one of $u$ or $v$ belongs to $V'$:
  $$\forall (u, v) \in E, \quad (u \in V' \lor v \in V')$$
- **Proof of Membership in NP**:
  - *Certificate*: A candidate vertex subset $V' \subseteq V$.
  - *Verifier*:
    1. Check that $|V'| \le k$ in $O(|V|)$ time.
    2. Check that for each edge $(u, v) \in E$, either $u \in V'$ or $v \in V'$. For $|E|$ edges, this takes $O(|V| + |E|)$ time.
    Since verification runs in linear time $O(|V| + |E|)$, $\text{VERTEX-COVER} \in \text{NP}$.
- **Proof of NP-Hardness**: Richard Karp (1972) established that $\text{3-SAT} \le_p \text{VERTEX-COVER}$ by constructing a graph where each variable is represented by a pair of connected literal vertices and each clause is represented by a 3-vertex triangle.

###### Example 3: Hamiltonian Cycle Problem (Decision Version)
- **Problem Statement**: Given a directed or undirected graph $G = (V, E)$, decide whether $G$ contains a simple cycle that visits every vertex $v \in V$ exactly once and returns to the starting vertex.
- **Proof of Membership in NP**:
  - *Certificate*: An ordered sequence of vertices $\langle v_1, v_2, \dots, v_n, v_1 \rangle$.
  - *Verifier*: Verify that the sequence contains all $n$ vertices with no duplicates, and check that each consecutive pair $(v_i, v_{i+1}) \in E$. Runs in $O(|V| + |E|)$ time.
- **Proof of NP-Hardness**: Reduced from Vertex Cover or 3-SAT via directed gadget graphs.

---

#### 4. Summary: Side-by-Side Comparison

| Feature | NP-Hard Problems | NP-Complete Problems |
| :--- | :--- | :--- |
| **Formal Definition** | $\forall L \in \text{NP}, \; L \le_p H$ | $C \in \text{NP} \quad \text{and} \quad \forall L \in \text{NP}, \; L \le_p C$ |
| **Membership in NP** | Not required (may lie outside $\text{NP}$) | Mandatory ($C \in \text{NP}$) |
| **Problem Formulation** | Decision, Optimization, Search, or Undecidable | Decision problems only ($\text{YES} / \text{NO}$) |
| **Polynomial Verification** | Not guaranteed (impossible for undecidable problems) | Guaranteed with a polynomial-sized certificate |
| **Canonical Examples** | TSP (Optimization), Halting Problem, Max Clique Size | 3-SAT, Vertex Cover, Hamiltonian Cycle, Subset Sum |
| **Impact if Solved in $O(n^k)$** | Implies $\text{P} = \text{NP}$ (if $H$ is decidable) | Directly proves $\text{P} = \text{NP}$ |"""


sol_2023_q2d = r"""### Solution

---

#### 1. Does Every NP Problem Belong to P?

##### A. Mathematical Formulation of the Question
The question *"Is every NP problem also in P?"* asks whether the set inclusion:
$$\text{NP} \subseteq \text{P}$$
holds true.

We already know with mathematical certainty that:
$$\text{P} \subseteq \text{NP}$$
Because any problem that can be *solved* in deterministic polynomial time can also be *verified* in deterministic polynomial time (the verifier simply executes the deterministic polynomial-time algorithm, ignoring any certificate).

Therefore, the question $\text{NP} \subseteq \text{P}$ is logically equivalent to the famous open question:
$$\text{Does } \text{P} = \text{NP}?$$

##### B. Current Scientific Status
- **Current Answer**: **It is unknown**. Whether every problem in $\text{NP}$ is also in $\text{P}$ remains the most profound unsolved problem in theoretical computer science and mathematics.
- **Scientific Consensus**: The overwhelming majority of computer scientists and complexity theorists conjecture that:
  $$\text{P} \ne \text{NP}$$
  This conjecture means that **NOT every NP problem is in P**. That is, there exist problems whose solutions can be verified efficiently in polynomial time, but which cannot be solved in polynomial time by any deterministic algorithm.

##### C. Theoretical Barriers to Resolving the Question
Proving $\text{P} \ne \text{NP}$ has resisted decades of intense research due to three established mathematical barriers:
1. **Relativization Barrier (Baker, Gill, Solovay, 1975)**: There exist oracle worlds $A$ and $B$ such that $\text{P}^A = \text{NP}^A$ while $\text{P}^B \ne \text{NP}^B$. Therefore, standard diagonalization techniques cannot resolve the question.
2. **Natural Proofs Barrier (Razborov, Rudich, 1994)**: Any standard combinatorial proof technique that attempts to prove circuit lower bounds would inadvertently break secure pseudorandom number generators, which is widely believed to be impossible.
3. **Algebrization Barrier (Aaronson, Wigderson, 2008)**: Even algebraic techniques that generalize beyond relativization are insufficient to separate $\text{P}$ from $\text{NP}$.

---

#### 2. The Two Theoretical Scenarios

```text
       SCENARIO A: P != NP                       SCENARIO B: P = NP
      (Widely Conjectured)                      (Theoretical Collapse)

   +--------------------------+               +--------------------------+
   |           NP             |               |                          |
   |   +------------------+   |               |         P = NP           |
   |   |        P         |   |               |                          |
   |   | (Easy to solve   |   |               | (Every problem verifiable|
   |   |  & verify)       |   |               |  in polynomial time is   |
   |   +------------------+   |               |  solvable in polynomial  |
   |                          |               |  time)                   |
   |   (Hard to solve,        |               |                          |
   |    easy to verify)       |               |                          |
   +--------------------------+               +--------------------------+
```

1. **If $\text{P} \ne \text{NP}$**:
   - $\text{P}$ is a strict subset of $\text{NP}$ ($\text{P} \subsetneq \text{NP}$).
   - NP-complete problems (such as 3-SAT, Traveling Salesperson, and Vertex Cover) require super-polynomial (exponential, e.g., $2^{\Omega(n)}$) time in the worst case.
   - Verification is fundamentally easier than discovery.
2. **If $\text{P} = \text{NP}$**:
   - Every problem whose solution can be efficiently verified can also be efficiently found.
   - There is no intrinsic hardness in combinatorial search.

---

#### 3. Profound Significance of the P vs NP Question

##### A. The Clay Mathematics Institute Millennium Prize
In May 2000, the **Clay Mathematics Institute (CMI)** designated the $\text{P}$ vs $\text{NP}$ problem as one of the seven **Millennium Prize Problems**, offering a **\$1,000,000 reward** for the first correct mathematical proof resolving whether $\text{P} = \text{NP}$. It is the only Millennium problem that originated within theoretical computer science.

##### B. Philosophical & Epistemological Implications
In a famous 1956 letter to John von Neumann, **Kurt Gödel** first articulated the essence of the $\text{P}$ vs $\text{NP}$ problem: *Can mathematical creativity be mechanized?*

As complexity theorist **Scott Aaronson** famously observed:
> *"If $\text{P} = \text{NP}$, then the world would be a profoundly different place than we usually imagine it to be... There would be no special value in 'creative genius,' since every person who could appreciate a symphony would be Mozart, and every person who could follow a step-by-step mathematical argument would be Gauss."*

If $\text{P} = \text{NP}$, verifying whether a mathematical proof of length $N$ is correct takes polynomial time $O(N)$. Consequently, finding the proof itself would take only polynomial time. An algorithm could automatically discover proofs for open mathematical conjectures (e.g., the Riemann Hypothesis) in minutes.

---

#### 4. Practical Impact Across Key Domains (With Concrete Examples)

##### Domain 1: Cryptography and Cybersecurity
Modern global security and digital commerce rest on the assumption that certain mathematical problems are easy to compute in one direction but intractable to reverse without a secret key (trapdoor one-way functions).

- **RSA Encryption**: Relies on the hardness of **Integer Factorization**. Given two prime numbers $p$ and $q$, multiplying them $N = p \cdot q$ takes $O(\log^2 N)$ time (in $\text{P}$). However, recovering $p$ and $q$ from $N$ belongs to $\text{NP}$, with no known polynomial-time algorithm.
- **Elliptic Curve Cryptography (ECC) & Diffie-Hellman**: Rely on the **Discrete Logarithm Problem**.
- **Consequence of $\text{P} = \text{NP}$**:
  - One-way functions **cannot exist** if $\text{P} = \text{NP}$.
  - Every public-key cryptosystem (RSA, ECC), digital signature scheme, HTTPS secure web protocol, online banking security, and cryptocurrency blockchain would be **completely broken instantaneously**.

##### Domain 2: Computational Biology, Medicine, and Healthcare
Living organisms function through macromolecular folding and biochemical interactions governed by minimum-energy configurations.

- **Protein Structure Prediction**: Predicting the native 3D tertiary structure of a protein from its 1D amino acid sequence is an NP-hard optimization problem. While Nature folds proteins in milliseconds, simulating this on classical computers requires vast computational clusters (e.g., AlphaFold, Folding@home).
- **De Novo Drug Design**: Identifying small molecules that bind with optimal affinity to active sites on viral proteins or cancer enzymes requires exploring an astronomical chemical space ($> 10^{60}$ compounds).
- **Consequence of $\text{P} = \text{NP}$**:
  - Finding optimal drug molecules and predicting exact protein-ligand docking would become computationally trivial.
  - Cures for diseases, tailored targeted cancer therapies, and synthetic enzyme designs could be synthesized computationally in hours.

##### Domain 3: Operations Research, Logistics, and Supply Chains
Modern industrial efficiency is constrained by combinatorial optimization problems.

- **Traveling Salesperson Problem (TSP) & Vehicle Routing (VRP)**: Delivery companies (such as FedEx, DHL, UPS) optimize routes for thousands of delivery vehicles daily. Even a 2% improvement saves hundreds of millions of dollars in fuel and carbon emissions. Because TSP is NP-hard, companies currently rely on heuristics that yield sub-optimal approximations.
- **Airline Crew Scheduling & VLSI Chip Routing**: Scheduling airline crews and laying out billions of microscopic transistors on silicon chips without wire crossings are NP-complete problems.
- **Consequence of $\text{P} = \text{NP}$**:
  - Global logistics, power grid distribution, supply chains, and manufacturing pipelines could be solved with **mathematically perfect efficiency**, eliminating billions of dollars in logistical waste.

##### Domain 4: Artificial Intelligence & Machine Learning
- **Optimal Neural Network Training**: Training a neural network to achieve minimum error over a training dataset is an NP-hard non-convex optimization problem. Current deep learning relies on heuristic approximations like stochastic gradient descent (SGD), which often get trapped in local minima.
- **Consequence of $\text{P} = \text{NP}$**:
  - Optimal training of machine learning architectures would become deterministic and exact, propelling artificial intelligence to superhuman capabilities across all cognitive tasks.

##### Summary of Impact
| Field | Status Quo ($\text{P} \ne \text{NP}$) | If $\text{P} = \text{NP}$ |
| :--- | :--- | :--- |
| **Cryptography** | Secure public-key ciphers (RSA, ECC, AES) | Total collapse of digital security and encryption |
| **Biomedicine** | Heuristic simulations for protein folding and drugs | Instant cures, de novo proteins, automated drug design |
| **Logistics / AI** | Approximation heuristics for TSP, routing, neural nets | Perfectly optimal solutions in polynomial time |
| **Mathematics** | Human mathematicians construct proofs over years | Automated mathematical theorem proving in seconds |"""
