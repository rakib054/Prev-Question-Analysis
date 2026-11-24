# scripts/build_topic_20.py
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOLUTIONS_DIR = ROOT / "data" / "solutions" / "algo"
SOLUTIONS_DIR.mkdir(parents=True, exist_ok=True)
TARGET_FILE = SOLUTIONS_DIR / "topic_20.json"

solutions = {}

# ----------------------------------------------------------------------
# 1. algo-2024-q5c
# ----------------------------------------------------------------------
solutions["algo-2024-q5c"] = r"""### Solution: algo-2024-q5c

#### 1. Core Concepts & Definitions

Both **Approximation Algorithms** and **Monte Carlo Algorithms** are algorithmic paradigms designed to tackle computationally hard problems (typically $\mathcal{NP}$-hard problems or complex counting/decision problems) where finding an exact solution deterministically in polynomial time is believed or known to be infeasible. However, their underlying mathematical philosophies, working principles, sources of uncertainty, and performance guarantees are fundamentally distinct.

---

#### 2. Fundamental Working Principles

##### A. Approximation Algorithms
1. **Working Principle:**
   - An approximation algorithm is primarily a **deterministic** algorithm designed for **$\mathcal{NP}$-hard optimization problems**.
   - Instead of searching exhaustively for the true optimum $F^*$ in exponential time, it uses carefully designed polynomial-time heuristics (such as greedy strategies, linear programming relaxations, or dynamic programming state-scaling).
   - The key principle is that it provides a **mathematically proven, deterministic worst-case bound** on the quality of the solution produced.
2. **Mathematical Guarantees:**
   - For a minimization problem with optimal value $F^*$ and approximate value $\hat{F}$, the algorithm guarantees an approximation ratio $\rho \ge 1$ such that:
     $$\frac{\hat{F}}{F^*} \le \rho, \quad \forall I$$
   - Alternatively, in terms of relative error $\varepsilon > 0$:
     $$\frac{|\hat{F} - F^*|}{F^*} \le \varepsilon$$
   - **Deterministic Behavior:** For a given input instance $I$, the algorithm will *always* return the exact same output $\hat{F}(I)$, and that output is *guaranteed* to never be worse than the theoretical bound. It never produces an invalid or unfeasible solution.

##### B. Monte Carlo Algorithms
1. **Working Principle:**
   - A Monte Carlo algorithm is a **randomized** algorithm whose logic depends on coin flips or pseudo-random number generators.
   - It runs in **strictly deterministic or bounded time**, but it has a **non-zero probability of producing an incorrect or suboptimal result**.
   - The error is strictly **probabilistic**, not an approximation bound. For decision problems, it may produce a false positive or false negative; for optimization problems, it may fail to find the global optimum with some bounded probability $\delta \in (0, 1)$.
2. **Error Amplification & Repetition:**
   - A single run succeeds with probability $p \ge 1 - \delta$.
   - Because runs are statistically independent, executing the algorithm $k$ times independently reduces the probability of failure exponentially:
     $$P(\text{failure after } k \text{ trials}) \le \delta^k$$
     $$P(\text{success after } k \text{ trials}) \ge 1 - \delta^k$$
   - By choosing $k = \lceil \log_{1/\delta}(1/\eta) \rceil$, the error probability can be driven down below any arbitrarily small threshold $\eta > 0$ in polynomial time.

---

#### 3. Comprehensive Comparison Table

| Feature / Dimension | Approximation Algorithm | Monte Carlo Algorithm |
| :--- | :--- | :--- |
| **Primary Domain** | $\mathcal{NP}$-hard Optimization problems (Minimization / Maximization). | Decision problems, counting problems, numerical integration, and optimization. |
| **Execution Nature** | Typically **deterministic** (can be derandomized). | Inherently **randomized** (uses random coin flips). |
| **Running Time** | Strictly **polynomial time** $O(n^c)$ in the worst case. | Strictly **bounded / fixed running time** per iteration. |
| **Source of Imperfection** | Heuristic relaxation of combinatorial constraints. | Stochastic sampling; random coin flips may explore an unrepresentative path. |
| **Nature of Guarantee** | **Absolute worst-case bound on solution value:** Guaranteed to be within factor $\rho$ of optimal ($\hat{F} \le \rho F^*$). | **Probabilistic correctness:** The output is exact/correct with probability $\ge 1 - \delta$, but may be flat-out wrong with probability $\le \delta$. |
| **Effect of Repetition** | **Zero effect:** Repeating a deterministic algorithm on the same instance yields the exact same output. | **Exponential error reduction:** Repeating $k$ times reduces failure probability from $\delta$ to $\delta^k$. |
| **Verification of Output** | Checking whether $\hat{F}$ is truly optimal is $\mathcal{NP}$-hard; however, feasibility is guaranteed. | In one-sided error algorithms (e.g. Miller-Rabin), a "composite" witness can be verified in $O(1)$ or polynomial time. |
| **Canonical Example** | • LPT rule for Makespan Scheduling ($\rho = 4/3 - 1/3m$).<br>• 2-approximation for Vertex Cover.<br>• Christofides' 1.5-approximation for Metric TSP. | • Karger's Min-Cut Algorithm.<br>• Miller-Rabin Primality Test.<br>• Monte Carlo Integration (estimating $\pi$). |

---

#### 4. Illustrative Examples Demonstrating the Distinction

##### Example 1: Approximation Algorithm — Greedy LPT for Machine Scheduling
- **Objective:** Schedule $n$ jobs on $m$ identical machines to minimize makespan $\hat{F}$.
- **How it works:** Sort tasks in descending order of processing time and deterministically assign each task to the least loaded machine.
- **Guarantee:** Graham's theorem guarantees that $\frac{\hat{F}}{F^*} \le \frac{4}{3} - \frac{1}{3m}$.
- **Result:** The algorithm **never fails**. It runs in $O(n \log n)$ time. It does not produce an incorrect schedule; it produces a feasible schedule whose makespan is mathematically bounded relative to the unknown optimal makespan $F^*$.

##### Example 2: Monte Carlo Algorithm — Karger's Min-Cut Algorithm
- **Objective:** Find the minimum cut of an undirected multigraph $G = (V, E)$.
- **How it works:** Pick edges uniformly at random and contract them until only two meta-vertices remain. The remaining cross-edges form a candidate cut.
- **Guarantee:** A single execution finds the true global minimum cut with probability at least:
  $$p \ge \frac{2}{n(n-1)}$$
- **Result:** A single run might produce a cut that is NOT minimal (i.e. an incorrect answer). However, the running time is strictly bounded at $O(n^2)$. By repeating the contraction process $N = \frac{n(n-1)}{2} \ln(1/\delta)$ times and taking the minimum cut observed across all runs, the probability of failing to find the true min-cut is bounded by:
  $$\left(1 - \frac{2}{n(n-1)}\right)^N \le e^{-\ln(1/\delta)} = \delta$$

---

#### 5. Conclusion

In summary:
- **Approximation algorithms** sacrifice *absolute optimality* in favor of *polynomial efficiency*, while retaining *deterministic, worst-case mathematical bounds* on the degree of suboptimality.
- **Monte Carlo algorithms** sacrifice *absolute certainty of correctness* in favor of *speed and tractability*, using *randomness* where an incorrect result may occur with a strictly controlled probability that can be made arbitrarily negligible via repetition.
"""

# ----------------------------------------------------------------------
# 2. algo-2024-q7b
# ----------------------------------------------------------------------
solutions["algo-2024-q7b"] = r"""### Solution: algo-2024-q7b

#### 1. Problem Formulation & Definitions

##### Problem Statement: Scheduling Independent Tasks on Identical Processors
- **Input:** A set of $n$ independent tasks $T = \{T_1, T_2, \dots, T_n\}$ with processing times $\{t_1, t_2, \dots, t_n\}$, and $m$ identical parallel processors/machines $\{M_1, M_2, \dots, M_m\}$.
- **Objective:** Assign each task to one processor such that the **makespan** (the maximum completion time of any processor) is minimized:
  $$\min F = \max_{1 \le i \le m} L_i, \quad \text{where } L_i = \sum_{j \in S_i} t_j$$
  and $S_i$ is the subset of tasks assigned to processor $M_i$.
- **Notations:**
  - $F^*$: The makespan of an **optimal schedule**.
  - $\hat{F}$: The makespan obtained by the **Longest Processing Time (LPT)** heuristic.

##### Definition of $\varepsilon$-Approximation Algorithm
An algorithm $A$ is an **$\varepsilon$-approximation algorithm** for an optimization problem if for every problem instance $I$:
$$\frac{|\hat{F}(I) - F^*(I)|}{F^*(I)} \le \varepsilon$$
where $\varepsilon \ge 0$ is a fixed constant. For minimization problems, this is equivalent to:
$$\frac{\hat{F}}{F^*} \le 1 + \varepsilon$$

---

#### 2. The LPT (Longest Processing Time) Rule
1. **Sort** all $n$ tasks in non-increasing (descending) order of their processing times:
   $$t_1 \ge t_2 \ge t_3 \ge \dots \ge t_n$$
2. **Assign** the first $m$ tasks to the $m$ processors (one task per processor).
3. **Iterate:** Whenever a processor becomes free (or has the minimum current cumulative load), assign the next largest available task to it.
4. **Tie-Breaking:** If multiple processors have identical minimum loads, assign the task to the processor with the lowest index.

---

#### 3. Fundamental Lower Bounds on Optimal Makespan $F^*$
For any instance of the independent tasks scheduling problem:
1. **Average Load Bound:** The optimal makespan cannot be less than the total workload distributed evenly across all $m$ processors:
   $$F^* \ge \frac{1}{m} \sum_{j=1}^n t_j$$
2. **Maximum Task Bound:** The optimal makespan cannot be less than the processing time of the largest individual task:
   $$F^* \ge \max_{1 \le j \le n} t_j = t_1$$
3. **Pigeonhole Pair Bound:** If $n > m$, at least one processor in the optimal schedule must process at least two tasks. Therefore, if we consider any task $t_k$ with $k \ge m+1$:
   $$F^* \ge 2 t_k \quad (\text{specifically, } F^* \ge 2 t_{m+1})$$

---

#### 4. Statement of Graham's Theorem (1969)
For any instance of the scheduling problem on $m$ identical processors, the makespan $\hat{F}$ produced by the LPT algorithm satisfies:
$$\frac{\hat{F}}{F^*} \le \frac{4}{3} - \frac{1}{3m}$$
Equivalently, the relative error satisfies:
$$\frac{\hat{F} - F^*}{F^*} \le \frac{1}{3} - \frac{1}{3m} < \frac{1}{3}$$
Thus, LPT is an $\varepsilon$-approximation algorithm with $\varepsilon = \frac{1}{3} - \frac{1}{3m} \le \frac{1}{3}$.

---

#### 5. Rigorous Proof by Contradiction

We prove Graham's theorem using a minimal counterexample argument (as presented in Nihal Sir's lecture notes, pp. 59–60).

##### Step 1: Assumption of a Violating Counterexample
Assume, for the sake of contradiction, that there exists at least one instance for which the LPT schedule violates the bound:
$$\frac{\hat{F}}{F^*} > \frac{4}{3} - \frac{1}{3m} \iff \frac{\hat{F} - F^*}{F^*} > \frac{1}{3}\left(1 - \frac{1}{m}\right)$$

##### Step 2: Minimal Violating Instance
Among all violating instances, choose an instance $I = (t_1, t_2, \dots, t_n)$ with the **minimum number of tasks $n$**.
- In this minimal counterexample, the task that finishes last (the task whose completion time equals the makespan $\hat{F}$) **must be the very last task $t_n$**.
- *Justification:* If some task $t_k$ with $k < n$ were the task that finished last, removing all tasks $t_{k+1}, \dots, t_n$ would yield an instance with fewer tasks having the same makespan $\hat{F}$ and an optimal makespan $F^{*\prime} \le F^*$, which would still violate the inequality. This contradicts the minimality of $n$. Hence, $t_n$ is uniquely the task that completes at time $\hat{F}$.

##### Step 3: Load Analysis Before Assigning $t_n$
Let processor $M_i$ be the processor to which the last task $t_n$ is assigned.
- When $t_n$ is assigned, processor $M_i$ has the **minimum load** among all $m$ processors.
- Therefore, the load on $M_i$ just before assigning $t_n$ is:
  $$L_i = \hat{F} - t_n$$
- Since $L_i$ is the minimum load among all $m$ processors at that moment, it must be less than or equal to the average load of the first $n-1$ tasks:
  $$\hat{F} - t_n \le \frac{1}{m} \sum_{j=1}^{n-1} t_j$$
- We express $\sum_{j=1}^{n-1} t_j$ as $\sum_{j=1}^n t_j - t_n$:
  $$\hat{F} - t_n \le \frac{1}{m} \left(\sum_{j=1}^n t_j - t_n\right) = \frac{1}{m} \sum_{j=1}^n t_j - \frac{t_n}{m}$$
- Adding $t_n$ to both sides:
  $$\hat{F} \le \frac{1}{m} \sum_{j=1}^n t_j + \left(1 - \frac{1}{m}\right) t_n$$

##### Step 4: Relating to Optimal Makespan $F^*$
Using the average load lower bound $F^* \ge \frac{1}{m} \sum_{j=1}^n t_j$:
$$\hat{F} \le F^* + \left(1 - \frac{1}{m}\right) t_n$$
Subtracting $F^*$ from both sides:
$$\hat{F} - F^* \le \left(1 - \frac{1}{m}\right) t_n$$
Dividing by $F^*$:
$$\frac{\hat{F} - F^*}{F^*} \le \left(1 - \frac{1}{m}\right) \frac{t_n}{F^*}$$

##### Step 5: Deducing the Size of Task $t_n$
By our initial assumption of a violating instance:
$$\frac{\hat{F} - F^*}{F^*} > \frac{1}{3}\left(1 - \frac{1}{m}\right)$$
Combining the two inequalities:
$$\frac{1}{3}\left(1 - \frac{1}{m}\right) < \frac{\hat{F} - F^*}{F^*} \le \left(1 - \frac{1}{m}\right) \frac{t_n}{F^*}$$
Since $m \ge 2$, we have $\left(1 - \frac{1}{m}\right) > 0$. Dividing both sides by $\left(1 - \frac{1}{m}\right)$:
$$\frac{1}{3} < \frac{t_n}{F^*} \implies t_n > \frac{F^*}{3}$$

##### Step 6: The Contradiction via Task Counting
- Since the tasks were sorted in descending order:
  $$t_1 \ge t_2 \ge \dots \ge t_n > \frac{F^*}{3}$$
  every task in the instance has processing time strictly greater than $F^*/3$.
- In any valid schedule, if a processor is assigned **3 or more tasks**, its total completion time would strictly exceed:
  $$3 \times t_n > 3 \times \frac{F^*}{3} = F^*$$
- Therefore, in an optimal schedule with makespan $F^*$, **no processor can process 3 or more tasks**. Every processor can process at most 2 tasks!
- This implies the total number of tasks is bounded by:
  $$n \le 2m$$

##### Step 7: Optimality for $n \le 2m$
- It is a foundational property of LPT scheduling that **for any instance where $n \le 2m$, the LPT algorithm always produces an OPTIMAL schedule** ($\hat{F} = F^*$).
- *Reasoning:* When $n \le 2m$, LPT places the $m$ largest tasks on separate processors, and then matches the remaining tasks $t_{m+1}, \dots, t_n$ in reverse order (pairing the longest remaining with the shortest already scheduled). This produces the exact optimal 2-partition across machines, meaning $\hat{F} = F^*$, so the relative error is $0$.
- But $\hat{F} = F^*$ directly contradicts our hypothesis that the relative error exceeds $\frac{1}{3} - \frac{1}{3m} > 0$!

##### Step 8: Conclusion
The assumption that a violating instance exists leads to an impossible contradiction. Therefore, no such counterexample exists.

Hence, for all instances:
$$\frac{\hat{F}}{F^*} \le \frac{4}{3} - \frac{1}{3m} \iff \frac{|\hat{F} - F^*|}{F^*} \le \frac{1}{3} - \frac{1}{3m}$$
Since $\frac{1}{3} - \frac{1}{3m} \le \frac{1}{3}$, the LPT algorithm is guaranteed to be an **$\varepsilon$-approximation algorithm** with:
$$\varepsilon = \frac{1}{3} - \frac{1}{3m} \le \frac{1}{3}$$
$$\tag*{$\blacksquare$}$$
"""

# ----------------------------------------------------------------------
# 3. algo-2023-q5c
# ----------------------------------------------------------------------
solutions["algo-2023-q5c"] = r"""### Solution: algo-2023-q5c

#### 1. Core Definitions: Las Vegas vs. Monte Carlo Algorithms

To determine whether the Rabin-Karp string matching algorithm belongs to the Las Vegas or Monte Carlo class, we recall the foundational definitions of randomized algorithms:

1. **Las Vegas Algorithm:**
   - **Correctness:** **Always deterministic and 100% correct**. It never outputs an incorrect result.
   - **Running Time:** **Random variable**. The execution time depends on random choices made by the algorithm (e.g., choice of pivot or prime modulus). It has a fast expected runtime, but a worst-case runtime that is slower.
   - *Motto:* "Always right, probably fast."

2. **Monte Carlo Algorithm:**
   - **Correctness:** **Probabilistic**. There is a non-zero probability $\delta > 0$ that the algorithm outputs an incorrect result (e.g., false positive or false negative).
   - **Running Time:** **Strictly bounded and deterministic**. It always terminates within a fixed, guaranteed time bound.
   - *Motto:* "Always fast, probably right."

---

#### 2. The Rabin-Karp Algorithm Mechanics

Given a text $T[1..n]$ and a pattern $P[1..m]$ over an alphabet $\Sigma$ with radix $d = |\Sigma|$:
1. **Hash Computation:** It computes the fingerprint hash $p = h(P)$ and rolling hashes $t_s = h(T[s..s+m-1])$ using modular arithmetic modulo a chosen prime $q$:
   $$h(P) = \left( \sum_{i=1}^m P[i] \cdot d^{m-i} \right) \bmod q$$
2. **Rolling Hash Update:** The hash for window $s+1$ is updated in $O(1)$ time:
   $$t_{s+1} = \left( d \cdot (t_s - T[s] \cdot d^{m-1}) + T[s+m] \right) \bmod q$$
3. **Collision / Spurious Hit:** If $t_s \ne p$, the substrings are guaranteed to be different ($T[s..s+m-1] \ne P$). However, if $t_s = p$, there are two possibilities:
   - **True Match:** $T[s..s+m-1] == P$.
   - **Spurious Hit (Hash Collision):** $h(T[s..s+m-1]) = h(P)$ even though $T[s..s+m-1] \ne P$.

---

#### 3. Classification of Rabin-Karp: Las Vegas vs. Monte Carlo

The classification of the Rabin-Karp algorithm depends entirely on **how spurious hits are handled in implementation**:

##### A. Standard Textbook Rabin-Karp is a **Las Vegas Algorithm**
In standard algorithmic literature (such as Cormen et al., CLRS Chapter 32):
- When a hash match occurs ($t_s = p$), the algorithm performs an **explicit character-by-character verification** between $T[s..s+m-1]$ and $P$.
- **Correctness Guarantee:**
  - Because every candidate match is explicitly verified character-by-character, **false positives are impossible**.
  - Because distinct hashes imply distinct strings, **false negatives are impossible**.
  - Thus, the algorithm is **always 100% correct**.
- **Running Time Behavior:**
  - If a prime $q$ is chosen randomly such that $q \ge m$, the probability of a spurious hit is small ($O(1/q)$).
  - The **expected running time** is $O(n + m)$.
  - In the worst case (where every window produces a hash collision, e.g., $T = a^n, P = a^m$ with bad hash parameters), character checks take $O(m)$ at every position, leading to a **worst-case running time of $O(n \cdot m)$**.
- **Conclusion:** Because the output is *always correct* and the running time is a *random variable*, **standard Rabin-Karp is strictly a Las Vegas algorithm**.

##### B. Fingerprinting / Unverified Rabin-Karp is a **Monte Carlo Algorithm**
In distributed databases, network packet inspection, or massive streaming applications:
- Performing character-by-character checks on disk or across network channels may be prohibitively expensive.
- In this variant, if $t_s = p$, the algorithm **declares a match immediately without character verification**.
- **Running Time Guarantee:**
  - The running time is **strictly $O(n + m)$ deterministic**, with no worst-case degradation.
- **Error Probability:**
  - If a hash collision occurs, the algorithm outputs a **false positive**.
  - By choosing a random prime $q \in [2, M]$ where $M$ is sufficiently large, the probability of false positive can be bounded by $\le \frac{n \cdot m}{M}$.
- **Conclusion:** Because the running time is *strictly bounded* but the output has a *non-zero probability of error*, **unverified Rabin-Karp is a Monte Carlo algorithm**.

---

#### 4. Summary Table

| Evaluation Criterion | Standard Rabin-Karp (with Verification) | Unverified Rabin-Karp (Fingerprinting) |
| :--- | :--- | :--- |
| **Paradigm Classification** | **Las Vegas Algorithm** | **Monte Carlo Algorithm** |
| **Correctness** | Guaranteed 100% correct (No false positives or negatives). | Probabilistic (Has a small probability of false positives). |
| **Running Time** | Expected $O(n+m)$; Worst-case $O(n \cdot m)$. | Guaranteed $O(n+m)$ deterministic time. |
| **Random Choice** | Random prime $q$ avoids worst-case collision patterns. | Random prime $q$ guarantees bounded error probability. |
| **Typical Use Case** | Text editors, compilers, exact pattern search. | Stream deduplication, rsync, plagiarism detection. |
"""

# ----------------------------------------------------------------------
# 4. algo-2023-q6c
# ----------------------------------------------------------------------
solutions["algo-2023-q6c"] = r"""### Solution: algo-2023-q6c

#### 1. Why Do We Use Approximation Algorithms?

In computer science and operations research, many of the most vital practical optimization problems—such as the Traveling Salesperson Problem (TSP), 0/1 Knapsack, Vertex Cover, Set Cover, Bin Packing, and Multiprocessor Scheduling—belong to the class of **$\mathcal{NP}$-hard problems**.

##### The Fundamental Dilemma
1. **Intractability of Exact Solutions:**
   - Under the widely accepted premise that $\mathcal{P} \ne \mathcal{NP}$, there are no polynomial-time algorithms that can solve $\mathcal{NP}$-hard problems to exact optimality.
   - Exact methods (Brute-force, exhaustive Backtracking, or Branch & Bound) require worst-case exponential time $O(2^n)$ or factorial time $O(n!)$.
   - For practical input sizes (e.g., $n = 100$ or $n = 1000$), an exponential-time algorithm would take billions of years to complete—longer than the age of the universe.
2. **The Engineering Trade-off:**
   - In industry and real-time systems, an exact optimal answer delivered too late is completely useless.
   - An approximation algorithm strategically trades off **mathematical perfection (exact optimality)** in exchange for **computational tractability (polynomial running time)**.
3. **Approximation vs. Ad-Hoc Heuristics:**
   - Pure heuristics (such as simple genetic algorithms, simulated annealing, or rule-of-thumb greedy choices without proofs) may perform well on average test cases, but they provide **no worst-case guarantee** and can fail catastrophically on pathological inputs.
   - In contrast, an **approximation algorithm guarantees a mathematically proven performance bound**:
     $$\frac{\hat{F}}{F^*} \le \rho \quad \text{(for minimization)} \quad \text{or} \quad \frac{|\hat{F} - F^*|}{F^*} \le \varepsilon$$
   - This ensures that regardless of the input data, the solution will never deviate beyond the provable bound.

---

#### 2. Key Scenarios Where Approximation Algorithms Are Beneficial

Approximation algorithms are particularly beneficial and indispensable in the following scenarios:

##### 1. Real-Time & High-Throughput Resource Scheduling
- **Context:** Cloud computing clusters (e.g. Kubernetes, AWS EC2, Google Cloud), high-performance operating system schedulers, and network packet routers.
- **Problem:** Assigning millions of micro-tasks across thousands of heterogeneous servers to minimize makespan or latency.
- **Why Beneficial:** Decisions must be made in milliseconds. An exact integer programming solver is far too slow. An approximation algorithm like LPT (Longest Processing Time First) runs in $O(n \log n)$ time and guarantees that the makespan will be within $33\%$ of the theoretical optimum.

##### 2. Large-Scale Logistics, Routing, and Supply Chain Management
- **Context:** Global logistics companies (e.g. Amazon, DHL, FedEx) routing delivery vehicles across thousands of drop-off points daily (Traveling Salesperson Problem and Vehicle Routing Problem).
- **Why Beneficial:** Metric TSP is $\mathcal{NP}$-hard. Exact branch-and-cut solvers cannot scale to thousands of cities in dynamic route planning. Christofides' 1.5-approximation algorithm runs in $O(n^3)$ time and guarantees a tour within $50\%$ of the optimal length, saving millions of dollars in fuel and transit time.

##### 3. Big Data Analytics, Social Networks & Graph Mining
- **Context:** Finding influence-maximizing seeds, minimum vertex covers, or community clusters in massive social or web graphs with billions of nodes (e.g. Facebook, Twitter, LinkedIn).
- **Why Beneficial:** Exact graph algorithms fail due to memory and CPU bottlenecks. Greedy approximation algorithms for Set Cover or Vertex Cover run in near-linear time $O(V + E)$ with provable logarithmic or constant-factor bounds.

##### 4. Memory- and Power-Constrained Embedded & IoT Systems
- **Context:** Microcontrollers, drones, and edge IoT devices with limited battery capacity and memory (e.g. 64 KB RAM).
- **Why Beneficial:** Running exponential branch-and-bound or large dynamic programming tables would quickly exhaust device memory and drain the battery. Lightweight approximation algorithms provide near-optimal decisions with minimal computational overhead.

##### 5. Environments with Inherent Data Uncertainty and Measurement Noise
- **Context:** Financial portfolio optimization, sensor networks, and supply demand forecasting.
- **Why Beneficial:** The input parameters (future market prices, network traffic, transit times) are themselves noisy estimates with $\pm 5\%$ margin of error. Spending days computing an mathematically exact solution on inaccurate/noisy input data is fundamentally meaningless. A fast approximation algorithm matching the confidence interval of the input data is optimal from an engineering standpoint.

##### 6. Pruning and Bounding in Exact Branch-and-Bound Solvers
- **Context:** Advanced commercial optimization solvers (CPLEX, Gurobi).
- **Why Beneficial:** Fast approximation algorithms are run at root nodes and subtrees to quickly establish sharp upper and lower bounds, allowing massive branches of the search tree to be pruned early.

---

#### 3. Summary Comparison Matrix

| Problem | Exact Complexity | Practical Approximation Algorithm | Approximation Guarantee | Practical Advantage |
| :--- | :--- | :--- | :--- | :--- |
| **Multiprocessor Scheduling** | $\mathcal{NP}$-hard ($O(m^n)$) | LPT Rule | $\hat{F} \le \left(\frac{4}{3} - \frac{1}{3m}\right) F^*$ | Millisecond scheduling in cloud servers. |
| **Metric TSP** | $\mathcal{NP}$-hard ($O(n^2 2^n)$) | Christofides' Algorithm | $\hat{F} \le 1.5 \cdot F^*$ | Real-time vehicle routing and route planning. |
| **Vertex Cover** | $\mathcal{NP}$-hard ($O(1.27^k + kn)$) | Maximal Matching Heuristic | $\hat{F} \le 2 \cdot F^*$ | Near-linear network firewall placement. |
| **0/1 Knapsack** | $\mathcal{NP}$-hard ($O(n \cdot W)$) | FPTAS (Profit Rounding) | $\hat{F} \ge (1 - \varepsilon) F^*$ | Scalable resource packing for arbitrarily large capacities. |
| **Bin Packing** | $\mathcal{NP}$-hard ($O(2^n)$) | First-Fit / Best-Fit | $\hat{M} \le 1.7 \cdot M^* + 1$ | Instantaneous warehouse container packing. |
"""

# ----------------------------------------------------------------------
# 5. algo-2022-q7a
# ----------------------------------------------------------------------
solutions["algo-2022-q7a"] = r"""### Solution: algo-2022-q7a

#### 1. Definitions of Absolute and $\varepsilon$-Approximation Algorithms

##### A. Absolute Approximation Algorithm ($k$-Absolute)
Let $I$ be an instance of an optimization problem, $F^*(I)$ be the value of the optimal solution, and $\hat{F}(I)$ be the value of the feasible solution generated by an approximation algorithm $A$.
- An algorithm $A$ is a **$k$-absolute approximation algorithm** if there exists a fixed constant $k > 0$ such that for **every** instance $I$:
  $$|F^*(I) - \hat{F}(I)| \le k$$
- *Characteristics:* The absolute difference between the returned solution and the true optimum is bounded by a constant $k$, independent of the problem size, input parameters, or the magnitude of $F^*(I)$.

##### B. $\varepsilon$-Approximation Algorithm
- An algorithm $A$ is an **$\varepsilon$-approximation algorithm** if there exists a fixed constant $\varepsilon > 0$ such that for **every** instance $I$:
  $$\frac{|F^*(I) - \hat{F}(I)|}{F^*(I)} \le \varepsilon$$
- *Characteristics:* The relative error is bounded by a constant $\varepsilon$. For a maximization problem (such as 0/1 Knapsack):
  $$\hat{F}(I) \ge (1 - \varepsilon) F^*(I)$$
  For a minimization problem (such as Makespan Scheduling):
  $$\hat{F}(I) \le (1 + \varepsilon) F^*(I)$$

---

#### 2. Analysis of the Given 0/1 Knapsack Instance

We are given the following instance of the 0/1 Knapsack problem:
- Number of items: $n = 2$
- Profits: $(p_1, p_2) = (2, r)$
- Weights: $(w_1, w_2) = (1, r)$
- Knapsack capacity: $M = r$
- Constraints on parameters: $r > 1$ and $\varepsilon < 1$.

##### Step 1: Feasible Subsets and Optimal Profit $F^*$
Let us check the capacity constraint for all possible subsets of items:
1. **Empty set $\emptyset$:** Total weight = $0 \le r$, Total profit = $0$.
2. **Item 1 only $\{1\}$:** Total weight = $w_1 = 1$. Since $r > 1$, $w_1 \le M$ is satisfied. Total profit = $p_1 = 2$.
3. **Item 2 only $\{2\}$:** Total weight = $w_2 = r$. Since $M = r$, $w_2 \le M$ is satisfied. Total profit = $p_2 = r$.
4. **Both items $\{1, 2\}$:** Total weight = $w_1 + w_2 = 1 + r > r = M$. This subset violates the knapsack capacity and is **infeasible**.

Therefore, any feasible solution can contain at most one item.
- Since $r > 1$, the optimal profit is:
  $$F^* = \max(p_1, p_2) = \max(2, r) = \begin{cases} 2, & \text{if } 1 < r < 2 \\ r, & \text{if } r \ge 2 \end{cases}$$
- For sufficiently large $r$ (i.e. $r \ge 2$), the optimal choice is item 2 with profit:
  $$F^* = r$$

---

#### 3. Why Standard Greedy Fails on this Instance Family

The classical greedy heuristic for the knapsack problem sorts items by their **profit density** (profit-to-weight ratio $p_i / w_i$):
- Density of Item 1: $\frac{p_1}{w_1} = \frac{2}{1} = 2$
- Density of Item 2: $\frac{p_2}{w_2} = \frac{r}{r} = 1$

Since $\frac{p_1}{w_1} > \frac{p_2}{w_2}$ (as $2 > 1$ for all $r$), the greedy algorithm always selects **Item 1 first**:
- Remaining capacity after placing Item 1: $M - w_1 = r - 1$.
- It then considers Item 2: $w_2 = r > r - 1$, so Item 2 cannot fit.
- **Greedy Profit:** $\hat{F} = p_1 = 2$.

Now evaluate the errors for $r \ge 2$:
1. **Absolute Error:**
   $$|F^* - \hat{F}| = r - 2$$
   As $r \to \infty$, the absolute error $|F^* - \hat{F}| \to \infty$. Therefore, the standard greedy algorithm is **NOT an absolute approximation algorithm**.
2. **Relative Error:**
   $$\frac{|F^* - \hat{F}|}{F^*} = \frac{r - 2}{r} = 1 - \frac{2}{r}$$
   As $r \to \infty$, the relative error approaches $1$. For any fixed $\varepsilon < 1$, we can always choose $r > \frac{2}{1 - \varepsilon}$ such that the relative error exceeds $\varepsilon$. Therefore, the standard greedy algorithm is **NOT an $\varepsilon$-approximation algorithm**.

---

#### 4. Can We Find an Absolute and $\varepsilon$-Approximate Algorithm?

##### Perspective A: For this Specific 2-Item Instance Family
**YES**, we can trivially find both an absolute and an $\varepsilon$-approximate algorithm for this specific problem instance:
1. **Modified Greedy Algorithm:**
   - Instead of purely following profit density, compute both:
     - The greedy density selection: $\hat{F}_{\text{greedy}} = 2$.
     - The maximum profit of any single item that fits: $\max_{w_i \le M} p_i = \max(2, r) = r$ (for $r \ge 2$).
   - Output the better of the two: $\hat{F} = \max(\hat{F}_{\text{greedy}}, \max_{w_i \le M} p_i) = \max(2, r)$.
2. **Performance of Modified Algorithm:**
   - For all $r > 1$, $\hat{F} = F^*$.
   - **Absolute Error:** $|F^* - \hat{F}| = 0 \le k$ (for any $k > 0$).
   - **Relative Error:** $\frac{|F^* - \hat{F}|}{F^*} = 0 \le \varepsilon$ (for any $\varepsilon < 1$).
   - Running time: $O(1)$.
   - Hence, for this specific 2-item family, an exact polynomial-time algorithm exists, which trivially qualifies as both an absolute and an $\varepsilon$-approximation algorithm.

##### Perspective B: For the General 0/1 Knapsack Problem (Theoretical Rigor)
In the broader context of theoretical computer science (as established in Nihal Sir's lecture notes, pp. 56–57 and Sahni, 1975):
1. **Absolute Approximation is Impossible for General 0/1 Knapsack:**
   - **Theorem:** The general 0/1 Knapsack problem has **no polynomial-time absolute approximation algorithm** unless $\mathcal{P} = \mathcal{NP}$.
   - **Proof Summary (Contradiction via Scaling):** Suppose there existed a polynomial-time algorithm $A$ such that $|F^*(I) - \hat{F}(I)| \le k$ for a constant $k$. Given any instance $I$, construct instance $I'$ by multiplying all profits by $k+1$: $p_i' = (k+1) p_i$. Then $|F^*(I') - \hat{F}(I')| \le k$. But since all profits in $I'$ are multiples of $k+1$, both $F^*(I')$ and $\hat{F}(I')$ must be integer multiples of $k+1$. Two distinct multiples of $k+1$ differ by at least $k+1$. Therefore, $|F^*(I') - \hat{F}(I')| \le k$ can only hold if $F^*(I') = \hat{F}(I')$, meaning algorithm $A$ would solve the $\mathcal{NP}$-hard 0/1 Knapsack problem exactly in polynomial time, proving $\mathcal{P} = \mathcal{NP}$.
2. **$\varepsilon$-Approximation IS Possible for General 0/1 Knapsack:**
   - Unlike absolute approximation, the 0/1 Knapsack problem **admits a Fully Polynomial Time Approximation Scheme (FPTAS)** (Ibarra & Kim, 1975).
   - By scaling and rounding profits down:
     $$q_i = \left\lfloor \frac{p_i}{\delta} \right\rfloor, \quad \text{where } \delta = \frac{\varepsilon \cdot LB}{n}$$
     and solving the scaled instance using value-based dynamic programming, the algorithm runs in $O\left(n^3 / \varepsilon\right)$ time and guarantees:
     $$\frac{|F^* - \hat{F}|}{F^*} \le \varepsilon$$
   - Thus, for general 0/1 Knapsack, an $\varepsilon$-approximate algorithm **can always be found** for any chosen $\varepsilon < 1$.
"""

# ----------------------------------------------------------------------
# 6. algo-2022-q8a
# ----------------------------------------------------------------------
solutions["algo-2022-q8a"] = r"""### Solution: algo-2022-q8a

#### 1. Problem Specification

We are given a **Job Shop Scheduling** problem with 3 jobs and 3 machines ($M_0, M_1, M_2$).
Each job consists of an ordered sequence of tasks $(m, p)$, where $m$ is the required machine and $p$ is the processing time.

- **Job 0:**
  - Sequence of tasks: $[(0, 3), (1, 2), (2, 2)]$
  - Task 0,1: Machine $0$, processing time $= 3$
  - Task 0,2: Machine $1$, processing time $= 2$
  - Task 0,3: Machine $2$, processing time $= 2$
  - **Due date ($d_0$):** $5$
- **Job 1:**
  - Sequence of tasks: $[(0, 2), (2, 1), (1, 4)]$
  - Task 1,1: Machine $0$, processing time $= 2$
  - Task 1,2: Machine $2$, processing time $= 1$
  - Task 1,3: Machine $1$, processing time $= 4$
  - **Due date ($d_1$):** $7$
- **Job 2:**
  - Sequence of tasks: $[(1, 4), (2, 3)]$
  - Task 2,1: Machine $1$, processing time $= 4$
  - Task 2,2: Machine $2$, processing time $= 3$
  - **Due date ($d_2$):** $4$

##### Dispatching Rule
- **Longest Processing Time (LPT):** When a machine becomes free and multiple tasks are ready in its queue, dispatch the task with the longest processing time.
- **Tie-Breaking Rule:** Lowest Job ID (i.e. Job 0 before Job 1 before Job 2).

---

#### 2. Chronological Event-Driven Simulation Trace

We trace the system state at each event time $t$:

- **Time $t = 0$:**
  - Tasks ready at $t = 0$:
    - Job 0 Task 1: requires $M_0$, processing time $p = 3$.
    - Job 1 Task 1: requires $M_0$, processing time $p = 2$.
    - Job 2 Task 1: requires $M_1$, processing time $p = 4$.
  - **Machine $M_0$ Queue:** {Job 0 (3), Job 1 (2)}.
    - Under LPT, Job 0 ($p = 3$) has greater processing time than Job 1 ($p = 2$).
    - **Dispatch:** Job 0 starts on $M_0$ for interval $[0, 3]$.
  - **Machine $M_1$ Queue:** {Job 2 (4)}.
    - **Dispatch:** Job 2 starts on $M_1$ for interval $[0, 4]$.
  - **Machine $M_2$ Queue:** Empty. $M_2$ remains idle.

- **Time $t = 3$:**
  - Machine $M_0$ completes Job 0 Task 1.
  - Job 0's next task (Task 0,2: requires $M_1$, $p = 2$) becomes ready. However, $M_1$ is currently busy with Job 2 until $t = 4$. Job 0 waits in $M_1$'s queue.
  - Machine $M_0$ is now free. Ready in $M_0$'s queue: {Job 1 Task 1 ($p = 2$)}.
  - **Dispatch:** Job 1 starts on $M_0$ for interval $[3, 5]$.

- **Time $t = 4$:**
  - Machine $M_1$ completes Job 2 Task 1.
  - Job 2's next task (Task 2,2: requires $M_2$, $p = 3$) becomes ready.
  - Machine $M_1$ is now free. Ready in $M_1$'s queue: {Job 0 Task 2 ($p = 2$)}.
  - **Dispatch on $M_1$:** Job 0 starts on $M_1$ for interval $[4, 6]$.
  - Machine $M_2$ is currently free and idle. Ready in $M_2$'s queue: {Job 2 Task 2 ($p = 3$)}.
  - **Dispatch on $M_2$:** Job 2 starts on $M_2$ for interval $[4, 7]$.

- **Time $t = 5$:**
  - Machine $M_0$ completes Job 1 Task 1.
  - All tasks requiring $M_0$ are now complete! $M_0$ remains idle for the rest of the schedule.
  - Job 1's next task (Task 1,2: requires $M_2$, $p = 1$) becomes ready.
  - However, $M_2$ is busy with Job 2 until $t = 7$. Job 1 waits in $M_2$'s queue.

- **Time $t = 6$:**
  - Machine $M_1$ completes Job 0 Task 2.
  - Job 0's next task (Task 0,3: requires $M_2$, $p = 2$) becomes ready.
  - Machine $M_1$ becomes free (no tasks currently waiting for $M_1$).
  - Machine $M_2$ is busy until $t = 7$. Both Job 1 and Job 0 are now waiting in $M_2$'s queue.

- **Time $t = 7$:**
  - Machine $M_2$ completes Job 2 Task 2.
  - **Job 2 is fully finished at time $C_2 = 7$!**
  - Machine $M_2$ is now free. Ready in $M_2$'s queue:
    - Job 0 Task 3: processing time $p = 2$.
    - Job 1 Task 2: processing time $p = 1$.
  - **Applying LPT Rule on $M_2$:**
    - Processing times: Job 0 ($p = 2$) vs Job 1 ($p = 1$).
    - Since $2 > 1$, LPT selects **Job 0**!
  - **Dispatch on $M_2$:** Job 0 starts on $M_2$ for interval $[7, 9]$.

- **Time $t = 9$:**
  - Machine $M_2$ completes Job 0 Task 3.
  - **Job 0 is fully finished at time $C_0 = 9$!**
  - Machine $M_2$ is now free. Ready in $M_2$'s queue: {Job 1 Task 2 ($p = 1$)}.
  - **Dispatch on $M_2$:** Job 1 starts on $M_2$ for interval $[9, 10]$.

- **Time $t = 10$:**
  - Machine $M_2$ completes Job 1 Task 2. All tasks on $M_2$ are finished!
  - Job 1's next task (Task 1,3: requires $M_1$, $p = 4$) becomes ready.
  - Machine $M_1$ has been idle since $t = 6$.
  - **Dispatch on $M_1$:** Job 1 starts on $M_1$ for interval $[10, 14]$.

- **Time $t = 14$:**
  - Machine $M_1$ completes Job 1 Task 3.
  - **Job 1 is fully finished at time $C_1 = 14$!**
  - All tasks of all jobs are completed. Simulation terminates.

---

#### 3. Gantt Chart

```text
Time:       0    1    2    3    4    5    6    7    8    9   10   11   12   13   14
            |----|----|----|----|----|----|----|----|----|----|----|----|----|----|
Machine 0:  [  Job 0 (3)   ][ Job 1 (2) ] .........................................
Machine 1:  [       Job 2 (4)        ][ Job 0 (2) ] .......... [       Job 1 (4)        ]
Machine 2:  ................ [     Job 2 (3)    ][ Job 0 (2) ][J1(1)] ................
            |----|----|----|----|----|----|----|----|----|----|----|----|----|----|
```
*(Note: `.` denotes machine idle time).*

---

#### 4. Detailed Answers to Required Questions

##### (i) Makespan ($C_{\max}$)
The makespan is the maximum completion time across all jobs in the schedule:
$$C_{\max} = \max(C_0, C_1, C_2) = \max(9, 14, 7) = 14$$

##### (ii) Total Completion Time ($\sum C_j$)
The individual completion times of the jobs are:
- $C_0 = 9$
- $C_1 = 14$
- $C_2 = 7$

Total Completion Time:
$$\sum_{j=0}^2 C_j = C_0 + C_1 + C_2 = 9 + 14 + 7 = 30$$

##### (iii) Total Tardiness ($\sum T_j$)
Tardiness is defined as $T_j = \max(0, C_j - d_j)$, where $d_j$ is the due date:
- **Job 0:** $d_0 = 5 \implies T_0 = \max(0, 9 - 5) = 4$
- **Job 1:** $d_1 = 7 \implies T_1 = \max(0, 14 - 7) = 7$
- **Job 2:** $d_2 = 4 \implies T_2 = \max(0, 7 - 4) = 3$

Total Tardiness:
$$\sum_{j=0}^2 T_j = T_0 + T_1 + T_2 = 4 + 7 + 3 = 14$$

##### (iv) Utilization of the Machines
Machine utilization is the ratio of active processing time to total makespan horizon ($C_{\max} = 14$):

1. **Machine 0 ($M_0$):**
   - Active time = $3$ (Job 0) $+ 2$ (Job 1) $= 5$ units.
   - Idle time = $14 - 5 = 9$ units.
   - Utilization:
     $$U_0 = \frac{5}{14} \approx 0.3571 \implies 35.71\%$$

2. **Machine 1 ($M_1$):**
   - Active time = $4$ (Job 2) $+ 2$ (Job 0) $+ 4$ (Job 1) $= 10$ units.
   - Idle time = $14 - 10 = 4$ units.
   - Utilization:
     $$U_1 = \frac{10}{14} = \frac{5}{7} \approx 0.7143 \implies 71.43\%$$

3. **Machine 2 ($M_2$):**
   - Active time = $3$ (Job 2) $+ 2$ (Job 0) $+ 1$ (Job 1) $= 6$ units.
   - Idle time = $14 - 6 = 8$ units.
   - Utilization:
     $$U_2 = \frac{6}{14} = \frac{3}{7} \approx 0.4286 \implies 42.86\%$$

4. **Overall / Average Machine Utilization:**
   - Total workload processed = $5 + 10 + 6 = 21$ machine-time units.
   - Total capacity across 3 machines = $3 \times 14 = 42$ machine-time units.
   - Overall Utilization:
     $$U_{\text{avg}} = \frac{21}{42} = \frac{1}{2} = 50.0\%$$
"""

# ----------------------------------------------------------------------
# 7. algo-2021-q7a
# ----------------------------------------------------------------------
solutions["algo-2021-q7a"] = r"""### Solution: algo-2021-q7a

#### 1. Definition of Approximation Algorithm

An **Approximation Algorithm** is a polynomial-time heuristic algorithm designed for $\mathcal{NP}$-hard optimization problems that generates a feasible solution whose objective value is mathematically proven to be close to the optimal solution value.

##### Formal Properties
1. **Polynomial Running Time:** Its execution time is bounded by a polynomial in the input size $n$ (i.e. $O(n^c)$ for some constant $c$).
2. **Guaranteed Solution Quality:** It provides a provable worst-case bound on the ratio or difference between the generated solution value $\hat{F}(I)$ and the optimal solution value $F^*(I)$ for all problem instances $I$.
3. **Feasibility:** The solution returned always satisfies all problem constraints.

---

#### 2. Classification of Approximation Algorithms

Based on the nature and mathematical formulation of the performance guarantee, approximation algorithms are classified into five major categories (as detailed in Nihal Sir's lecture notes, pp. 53–54):

---

##### 1. $k$-Absolute Approximation Algorithm
- **Definition:** An algorithm $A$ is a $k$-absolute approximation algorithm if there exists a constant $k > 0$ such that for **every** instance $I$:
  $$|F^*(I) - \hat{F}(I)| \le k$$
- **Characteristics:** The absolute numerical error is bounded by a fixed constant $k$, regardless of how large the optimal value $F^*(I)$ becomes.
- **Example — Planar Graph 4-Coloring:**
  - Finding the chromatic number (minimum colors) of a planar graph is $\mathcal{NP}$-hard (deciding 3-colorability is $\mathcal{NP}$-complete).
  - By the Four Color Theorem, every planar graph is 4-colorable.
  - An algorithm can check if a planar graph is 0-colorable ($V = \emptyset$), 1-colorable ($E = \emptyset$), or 2-colorable (bipartite test in $O(V+E)$ time). If not bipartite, it simply returns $4$.
  - Since any non-bipartite planar graph has optimal chromatic number $F^* \in \{3, 4\}$, the returned value is $\hat{F} = 4$.
  - The maximum absolute error is:
    $$|F^* - \hat{F}| = 4 - 3 = 1 \le 1$$
  - Thus, this algorithm is a **1-absolute approximation algorithm** with running time $O(V+E)$.

---

##### 2. $f(n)$-Approximation Algorithm
- **Definition:** An algorithm $A$ is an $f(n)$-approximation algorithm if for every instance $I$ of size $n$, the relative error is bounded by a function $f(n)$ that depends on the input size $n$:
  $$\frac{|F^*(I) - \hat{F}(I)|}{F^*(I)} \le f(n)$$
- **Characteristics:** The error ratio may grow slowly as the input size $n$ increases (e.g. logarithmic growth).
- **Example — Greedy Set Cover:**
  - Given a universe $U$ of $n$ elements and a collection of subsets, find the minimum number of subsets covering $U$.
  - The greedy heuristic iteratively picks the subset covering the maximum number of currently uncovered elements.
  - The relative error is bounded by:
    $$f(n) = H(n) - 1 = \sum_{i=1}^n \frac{1}{i} - 1 \le \ln n$$
  - Thus, greedy set cover is an **$O(\ln n)$-approximation algorithm**.

---

##### 3. $\varepsilon$-Approximation Algorithm
- **Definition:** An $f(n)$-approximation algorithm is an $\varepsilon$-approximation algorithm if the relative error bound is bounded by a fixed constant $\varepsilon > 0$, independent of the input size $n$:
  $$\frac{|F^*(I) - \hat{F}(I)|}{F^*(I)} \le \varepsilon$$
- **Characteristics:** Provides a constant multiplicative factor guarantee across all instances regardless of input scale.
- **Example — LPT Scheduling for Independent Tasks:**
  - Scheduling $n$ tasks on $m$ identical processors to minimize makespan using the Longest Processing Time (LPT) rule.
  - By Graham's Theorem, the relative error satisfies:
    $$\frac{\hat{F} - F^*}{F^*} \le \frac{1}{3} - \frac{1}{3m} < \frac{1}{3}$$
  - Since the bound is strictly less than $1/3$ for all $n$ and $m$, LPT is an **$\varepsilon$-approximation algorithm** with $\varepsilon = 1/3$.

---

##### 4. Polynomial Time Approximation Scheme (PTAS)
- **Definition:** A family of approximation algorithms $A(\varepsilon)$ such that for **every fixed** $\varepsilon > 0$, $A(\varepsilon)$ generates a solution with relative error at most $\varepsilon$, and its running time is polynomial in the input size $n$:
  $$\text{Running Time} = O\left(n^{f(1/\varepsilon)}\right)$$
- **Characteristics:** The user can specify any desired accuracy $\varepsilon > 0$. However, the exponent of $n$ depends on $1/\varepsilon$ (e.g., $O(n^{1/\varepsilon})$). If $\varepsilon = 0.01$ (1% error), the complexity might become $O(n^{100})$, which is practically intractable.
- **Example — Sahni's PTAS for 0/1 Knapsack:**
  - Exhaustively evaluates all subsets of size up to $k = \lceil 1/\varepsilon \rceil$, and completes each subset using greedy fractional ranking.
  - Running time: $O(k \cdot n^{k+1}) = O\left(\frac{1}{\varepsilon} n^{1/\varepsilon + 1}\right)$.

---

##### 5. Fully Polynomial Time Approximation Scheme (FPTAS)
- **Definition:** An approximation scheme $A(\varepsilon)$ whose running time is polynomial in **both** the input size $n$ **and** the reciprocal of the error parameter $1/\varepsilon$:
  $$\text{Running Time} = O\left( \left(\frac{n}{\varepsilon}\right)^c \right) \quad \text{for a constant } c$$
- **Characteristics:** Represents the strongest possible approximation guarantee for an $\mathcal{NP}$-hard problem. The accuracy parameter $1/\varepsilon$ does NOT appear in the exponent.
- **Example — FPTAS for 0/1 Knapsack (Ibarra & Kim):**
  - Scales and rounds the profits of items: $q_i = \lfloor p_i / \delta \rfloor$ where $\delta = \frac{\varepsilon \cdot LB}{n}$, and solves using value-based dynamic programming.
  - Running time: $O\left(n^3 / \varepsilon\right)$ or $O\left(n^2 / \varepsilon\right)$.
  - For $1\%$ error ($\varepsilon = 0.01$), the runtime simply multiplies by $100$, rather than raising $n$ to the $100^{\text{th}}$ power.

---

#### 3. Summary Comparison Table

| Approximation Type | Performance Bound Formula | Dependence on $n$ | Canonical Example |
| :--- | :--- | :--- | :--- |
| **$k$-Absolute** | $\|F^*(I) - \hat{F}(I)\| \le k$ | Constant $k$ independent of $n$ | Planar Graph 4-Coloring ($k = 1$). |
| **$f(n)$-Approximation** | $\frac{\|F^* - \hat{F}\|}{F^*} \le f(n)$ | Scales as a function of $n$ | Greedy Set Cover ($f(n) = O(\ln n)$). |
| **$\varepsilon$-Approximation** | $\frac{\|F^* - \hat{F}\|}{F^*} \le \varepsilon$ | Constant $\varepsilon$ independent of $n$ | LPT Machine Scheduling ($\varepsilon = 1/3$). |
| **PTAS** | Relative error $\le \varepsilon$ | Polynomial in $n$: $O(n^{f(1/\varepsilon)})$ | Sahni's Knapsack PTAS ($O(n^{1/\varepsilon})$). |
| **FPTAS** | Relative error $\le \varepsilon$ | Polynomial in both $n$ and $1/\varepsilon$: $O((n/\varepsilon)^c)$ | Scaled Dynamic Programming Knapsack ($O(n^3/\varepsilon)$). |
"""

# ----------------------------------------------------------------------
# 8. algo-2021-q7c
# ----------------------------------------------------------------------
solutions["algo-2021-q7c"] = r"""### Solution: algo-2021-q7c

#### 1. Statement & Problem Formulation

The statement claims:
$$\text{"First-fit finds a 2-OPT solution."}$$

##### Problem Definition: One-Dimensional Bin Packing
- **Input:** A list of $n$ items with sizes $s_1, s_2, \dots, s_n$ where $0 < s_i \le 1$ (or normalized to bin capacity $B = 1$).
- **Goal:** Pack all $n$ items into the **minimum number of unit-capacity bins**.
- **Optimal Number of Bins:** Denoted by $M^*$ or $OPT$.
- **First-Fit (FF) Rule:** Process items sequentially in their given order. Place each incoming item into the **first bin** that has sufficient remaining capacity. If no currently open bin can accommodate the item, open a new bin.
- **2-OPT Solution:** A solution whose objective value $\hat{M}$ satisfies:
  $$\hat{M} \le 2 \cdot M^*$$
  That is, First-Fit guarantees an approximation ratio of at most $2$.

---

#### 2. Rigorous Proof / Justification

##### Key Lemma: The Capacity Invariant of First-Fit
> **Lemma:** In any packing produced by the First-Fit algorithm, **at most one bin can be half-full or less** (i.e. have a total load $\le \frac{1}{2}$).

###### Proof of Lemma (by Contradiction):
1. Let the bins opened by First-Fit be indexed in order: $B_1, B_2, \dots, B_m$, where $m = \hat{M}$ is the total number of bins used.
2. Suppose, for contradiction, that there exist **two distinct bins** $B_j$ and $B_k$ (with $1 \le j < k \le m$) such that both are at most half-full:
   $$\text{load}(B_j) \le \frac{1}{2} \quad \text{and} \quad \text{load}(B_k) \le \frac{1}{2}$$
3. Consider any item $x$ placed in the later bin $B_k$.
   - Since the total load of $B_k$ is at most $1/2$, the size of item $x$ cannot exceed the total load of $B_k$:
     $$s_x \le \text{load}(B_k) \le \frac{1}{2}$$
4. Now consider the state of the earlier bin $B_j$ when item $x$ was being placed:
   - The remaining capacity in bin $B_j$ was at least:
     $$1 - \text{load}(B_j) \ge 1 - \frac{1}{2} = \frac{1}{2}$$
5. Since the remaining space in $B_j$ is $\ge 1/2$ and $s_x \le 1/2$, item $x$ **could easily fit into bin $B_j$**!
6. According to the First-Fit rule, the algorithm checks bins in order $B_1, B_2, \dots$ and places the item into the *first* bin that has sufficient space.
7. Therefore, item $x$ would have been placed into bin $B_j$ (or an even earlier bin), and could **never** have been placed into bin $B_k$.
8. This contradiction proves our assumption false. Hence, **at most one bin can have a total load $\le \frac{1}{2}$**. All other $m - 1$ bins must be strictly more than half-full ($> \frac{1}{2}$). $\tag*{$\square$}$

---

##### Derivation of the 2-OPT Bound

##### Step 1: Lower Bound on Total Item Weight
Using our Lemma, out of the $m$ bins used by First-Fit, at least $m - 1$ bins each contain items with total weight strictly greater than $1/2$:
$$\sum_{i=1}^n s_i = \sum_{j=1}^m \text{load}(B_j) = \sum_{j=1}^{m-1} \text{load}(B_j) + \text{load}(B_m)$$
Since $\text{load}(B_j) > \frac{1}{2}$ for all $j \in \{1, 2, \dots, m-1\}$ and $\text{load}(B_m) > 0$:
$$\sum_{i=1}^n s_i > (m - 1) \cdot \frac{1}{2}$$

##### Step 2: Multiplying by 2
$$2 \sum_{i=1}^n s_i > m - 1 \implies m - 1 < 2 \sum_{i=1}^n s_i$$
Equivalently:
$$m < 2 \sum_{i=1}^n s_i + 1$$
Since $m$ is an integer, this implies:
$$m \le \left\lceil 2 \sum_{i=1}^n s_i \right\rceil$$

##### Step 3: Relating to the Optimal Solution $M^*$
The total capacity of the optimal packing $M^*$ must at least equal the sum of all item weights (Volume Lower Bound):
$$M^* \ge \sum_{i=1}^n s_i$$
Substituting $\sum_{i=1}^n s_i \le M^*$ into our inequality:
$$m - 1 < 2 M^*$$
Since $m$ and $M^*$ are integers, $m - 1 \le 2 M^* - 1$, which gives:
$$m \le 2 M^*$$

---

#### 3. Conclusion & Asymptotic Tightness

- We have proven that the number of bins used by First-Fit ($m$) satisfies:
  $$m \le 2 M^*$$
  which rigorously justifies that **First-Fit finds a 2-OPT solution**.
- *Historical / Asymptotic Note:* David S. Johnson (1973) refined this analysis to show that asymptotically, First-Fit satisfies:
  $$FF(I) \le \lfloor 1.7 M^* \rfloor$$
  However, the absolute upper bound $m \le 2 M^*$ holds unconditionally for every finite instance $I$, formally confirming the statement.
"""

# ----------------------------------------------------------------------
# 9. algo-2021-q8a
# ----------------------------------------------------------------------
solutions["algo-2021-q8a"] = r"""### Solution: algo-2021-q8a

#### 1. Definitions of Scheduling & Operations Research Metrics

In scheduling theory, project management (PERT/CPM), and operations research, the performance and temporal characteristics of jobs, machines, and project networks are evaluated using the following foundational metrics:

---

#### 1. Makespan ($C_{\max}$)
- **Definition:** The **makespan** is the total elapsed time required to complete an entire batch of jobs from the start of the first operation until the completion of the very last operation.
- **Mathematical Formulation:**
  For a set of $n$ jobs scheduled across $m$ machines, let $C_j$ denote the completion time of job $j$, and let $L_i$ denote the finishing time of machine $i$:
  $$C_{\max} = \max_{1 \le j \le n} C_j = \max_{1 \le i \le m} L_i$$
- **Significance:**
  - Minimizing makespan is the primary objective in multiprocessor scheduling, flow-shop, and job-shop environments.
  - A smaller makespan indicates higher throughput, minimized idle capacity, and optimal equipment utilization.

---

#### 2. Slack (Float)
- **Definition:** **Slack** (or float) represents the amount of time that a task, job, or project activity can be delayed beyond its earliest possible start time without delaying the overall project completion time or violating a promised due date.
- **Mathematical Formulations:**
  1. **Job Scheduling Context:**
     For a job $j$ with due date $d_j$, arrival time (or current time) $t$, and remaining processing time $P_j^{\text{rem}}$:
     $$\text{Slack}_j(t) = d_j - t - P_j^{\text{rem}}$$
  2. **Critical Path Method (CPM / PERT) Context:**
     For an activity with Earliest Start ($ES$), Latest Start ($LS$), Earliest Finish ($EF$), and Latest Finish ($LF$):
     $$\text{Total Slack} = LS - ES = LF - EF$$
- **Significance:**
  - **Positive Slack ($\text{Slack} > 0$):** Indicates a buffer/cushion; the activity has scheduling flexibility.
  - **Zero Slack ($\text{Slack} = 0$):** Indicates a **critical activity** on the critical path. Any delay directly delays project completion.
  - **Negative Slack ($\text{Slack} < 0$):** Indicates that the task is already behind schedule and the deadline cannot be met without intervention.

---

#### 3. Machine Utilization ($U$)
- **Definition:** **Utilization** is the proportion or percentage of available machine time during which the machine is actively performing productive work (as opposed to sitting idle).
- **Mathematical Formulation:**
  1. **Individual Machine Utilization ($U_i$):**
     Over a scheduling time horizon $T$ (typically $T = C_{\max}$):
     $$U_i = \frac{\text{Total Busy Time of Machine } i}{C_{\max}} \times 100\% = \frac{\sum_{j \in S_i} p_{ij}}{C_{\max}} \times 100\%$$
     where $p_{ij}$ is the processing time of job $j$ on machine $i$.
  2. **Average / System Utilization ($U_{\text{avg}}$):**
     Across all $m$ machines:
     $$U_{\text{avg}} = \frac{\sum_{i=1}^m \sum_{j \in S_i} p_{ij}}{m \cdot C_{\max}} \times 100\%$$
- **Significance:**
  - High utilization indicates efficient capital asset usage.
  - Idle time ($1 - U$) represents wasted resource capacity.

---

#### 4. Tardiness ($T_j$)
- **Definition:** **Tardiness** measures the amount of time by which the completion of a job exceeds its committed due date. If a job finishes on or before its due date, its tardiness is strictly zero.
- **Mathematical Formulation:**
  For job $j$ with completion time $C_j$ and due date $d_j$:
  - **Lateness ($L_j$):** $L_j = C_j - d_j$ (can be positive or negative).
  - **Tardiness ($T_j$):**
    $$T_j = \max(0, L_j) = \max(0, C_j - d_j) = [C_j - d_j]^+$$
  - **Total Tardiness:** $\sum_{j=1}^n T_j$
  - **Maximum Tardiness ($T_{\max}$):** $\max_{1 \le j \le n} T_j$
- **Significance:**
  - Unlike lateness (which rewards early completion with negative values), tardiness only penalizes late deliveries, accurately reflecting real-world contractual penalties and customer satisfaction.

---

#### 2. Summary Comparison Matrix

| Metric | Symbol | Mathematical Formula | Optimal Goal | Primary Application Field |
| :--- | :---: | :--- | :---: | :--- |
| **Makespan** | $C_{\max}$ | $\max_{1 \le j \le n} C_j$ | Minimize | Shop floor scheduling, parallel processors. |
| **Slack** | $S_j$ | $d_j - t - P_j^{\text{rem}} = LS - ES$ | Maximize / Balance | Project management (PERT/CPM). |
| **Utilization** | $U_i$ | $\frac{\sum p_{ij}}{C_{\max}} \times 100\%$ | Maximize | Factory capacity planning, cloud infrastructure. |
| **Tardiness** | $T_j$ | $\max(0, C_j - d_j)$ | Minimize | Due-date compliance, customer satisfaction. |
"""

# ----------------------------------------------------------------------
# 10. algo-2020-q5c
# ----------------------------------------------------------------------
solutions["algo-2020-q5c"] = r"""### Solution: algo-2020-q5c

#### 1. The Core Dilemma: $\mathcal{NP}$-Hardness and Computational Intractability

The necessity of approximation algorithms stems directly from the **$\mathcal{P}$ versus $\mathcal{NP}$ problem** and the computational boundaries of combinatorial optimization:

1. **Intractability of Real-World Problems:**
   - Hundreds of essential industrial and computational problems—including the Traveling Salesperson Problem (TSP), 0/1 Knapsack, Vertex Cover, Multiprocessor Scheduling, and Bin Packing—are **$\mathcal{NP}$-hard**.
   - If $\mathcal{P} \ne \mathcal{NP}$, no polynomial-time algorithm exists that can find the exact optimal solution for all instances of these problems.
2. **Combinatorial Explosion of Exact Algorithms:**
   - Exact methods such as brute-force search, dynamic programming, backtracking, and integer linear programming exhibit worst-case **exponential** ($O(2^n)$) or **factorial** ($O(n!)$) time complexity.
   - For an instance of size $n = 100$:
     $$2^{100} \approx 1.26 \times 10^{30} \text{ operations}$$
     Even on a supercomputer performing $10^{18}$ floating-point operations per second (1 ExaFLOP), computing this exact solution would take over **40,000 years**!

---

#### 2. The Practical Necessity

In engineering, logistics, telecommunications, and cloud systems, decisions cannot wait for exponential time:

1. **Polynomial-Time Execution:**
   - Approximation algorithms provide algorithms that run in **polynomial time** (e.g. $O(n \log n)$ or $O(n^2)$), delivering solutions in seconds or milliseconds even for millions of variables.
2. **Provable Mathematical Guarantees:**
   - Unlike pure heuristics (such as genetic algorithms or simulated annealing), approximation algorithms provide **provable worst-case performance bounds**:
     $$\frac{\hat{F}}{F^*} \le \rho \quad \text{or} \quad \frac{|\hat{F} - F^*|}{F^*} \le \varepsilon$$
   - This gives mission-critical systems mathematical safety that the solution will never be catastrophically poor.
3. **Diminishing Returns of Exact Optimality:**
   - In practice, a solution that is within $1\%$ or $5\%$ of the theoretical optimum obtained in $0.1$ seconds is immensely more valuable than an exact optimal solution obtained after three weeks of computation.
4. **Input Uncertainty & Robustness:**
   - Real-world input parameters (network latencies, travel times, market demands) are estimated with noise. Solving an inaccurate model to absolute mathematical precision is wasteful. Fast approximation algorithms match the practical fidelity of real-world data.
"""

# ----------------------------------------------------------------------
# 11. algo-2018-q4a
# ----------------------------------------------------------------------
solutions["algo-2018-q4a"] = r"""### Solution: algo-2018-q4a

#### 1. What Do You Mean by Approximation Algorithm?

An **Approximation Algorithm** is an efficient algorithm designed for optimization problems (typically $\mathcal{NP}$-hard problems) that runs in **polynomial time** and produces a feasible solution whose objective value is mathematically guaranteed to be close to the true optimal solution.

##### Key Defining Characteristics:
1. **Polynomial Time Complexity:** It must terminate in $O(n^c)$ time for a constant $c$, where $n$ is the input size.
2. **Feasibility:** The solution produced must satisfy all problem constraints.
3. **Provable Quality Guarantee (Approximation Ratio):**
   - For a minimization problem with optimal value $F^*$ and approximate value $\hat{F}$:
     $$\frac{\hat{F}}{F^*} \le \rho \quad (\rho \ge 1)$$
   - For a maximization problem:
     $$\frac{F^*}{\hat{F}} \le \rho \quad (\rho \ge 1) \iff \hat{F} \ge \frac{1}{\rho} F^*$$
   - In terms of relative error:
     $$\frac{|\hat{F} - F^*|}{F^*} \le \varepsilon$$

---

#### 2. Why Do We Need Approximation Algorithms?

We need approximation algorithms for the following critical reasons:

1. **Circumventing $\mathcal{NP}$-Hardness:**
   - Under the assumption that $\mathcal{P} \ne \mathcal{NP}$, exact polynomial-time algorithms do not exist for $\mathcal{NP}$-hard problems.
   - Approximation algorithms provide the only mathematically sound way to solve large-scale $\mathcal{NP}$-hard problems within reasonable time frames.
2. **Overcoming the Combinatorial Explosion:**
   - Exact methods (Brute-Force, Dynamic Programming, Backtracking, Branch & Bound) require exponential time ($O(2^n)$ or $O(n!)$). For realistic problem instances ($n > 50$), exact algorithms become unusable.
3. **Rigorous Guarantees vs. Blind Heuristics:**
   - Simple rules-of-thumb and meta-heuristics (like genetic algorithms or hill climbing) can get trapped in arbitrarily bad local minima with no error bound.
   - Approximation algorithms provide a **formal mathematical certificate** bounding the worst-case error, preventing catastrophic failure in production systems.
4. **Engineering Cost-Benefit Feasibility:**
   - In high-throughput environments (e.g. cloud task dispatchers, network packet routing, e-commerce order packing), spending hours to obtain a $0.5\%$ improvement over a solution generated in 5 milliseconds is economically unjustifiable.
5. **Handling Noisy and Dynamic Real-World Data:**
   - In practical applications, data parameters are subject to measurement errors and dynamic fluctuations. An approximate solution computed instantly is vastly superior to an outdated exact solution.
"""

# ----------------------------------------------------------------------
# 12. algo-2018-q5c
# ----------------------------------------------------------------------
solutions["algo-2018-q5c"] = r"""### Solution: algo-2018-q5c

#### 1. Problem Formulation

- **Number of Processors ($m$):** $m = 3$ identical parallel processors ($P_1, P_2, P_3$).
- **Number of Tasks ($n$):** $n = 7$ independent tasks.
- **Processing Times:**
  $$(t_1, t_2, t_3, t_4, t_5, t_6, t_7) = (5, 2, 2, 4, 3, 5, 3)$$
- **Objective:**
  1. Schedule the tasks using the **Longest Processing Time (LPT)** rule.
  2. Determine the makespan $\hat{F}$ of the LPT schedule.
  3. Find the **optimal schedule** and its makespan $F^*$.
  4. Calculate the **time difference** between LPT scheduling and optimal scheduling: $\Delta = \hat{F} - F^*$.

---

#### 2. LPT (Longest Processing Time) Scheduling

##### Step 1: Sort Tasks in Descending Order
Sorting the 7 processing times in non-increasing order:
$$\text{Sorted Tasks: } [5, 5, 4, 3, 3, 2, 2]$$

##### Step 2: Step-by-Step Task Assignment
We assign each task greedily to the processor with the **minimum current load**.
In case of a tie in minimum load, we assign the task to the processor with the lowest index ($P_1$ before $P_2$ before $P_3$).

| Step | Task Duration | Processor Current Loads $[L_1, L_2, L_3]$ Before Assignment | Assigned Processor | Updated Loads $[L_1, L_2, L_3]$ |
| :---: | :---: | :---: | :---: | :---: |
| 1 | **5** | $[0, 0, 0]$ | **$P_1$** (tie-breaker) | $[5, 0, 0]$ |
| 2 | **5** | $[5, 0, 0]$ | **$P_2$** (min load = 0) | $[5, 5, 0]$ |
| 3 | **4** | $[5, 5, 0]$ | **$P_3$** (min load = 0) | $[5, 5, 4]$ |
| 4 | **3** | $[5, 5, 4]$ | **$P_3$** (min load = 4) | $[5, 5, 7]$ |
| 5 | **3** | $[5, 5, 7]$ | **$P_1$** (min load = 5, tie-break) | $[8, 5, 7]$ |
| 6 | **2** | $[8, 5, 7]$ | **$P_2$** (min load = 5) | $[8, 7, 7]$ |
| 7 | **2** | $[8, 7, 7]$ | **$P_2$** (min load = 7, tie-break) | $[8, 9, 7]$ |

> **Note on Alternate Tie-Breaking at Step 7:**  
> If the last task $2$ were assigned to $P_3$ (which also had load $7$), the loads would be $[8, 7, 9]$. The maximum load remains $9$.

##### Step 3: Final LPT Allocation & Makespan
- Processor $P_1$: Tasks $\{5, 3\} \implies \text{Total Load } L_1 = 5 + 3 = 8$
- Processor $P_2$: Tasks $\{5, 2, 2\} \implies \text{Total Load } L_2 = 5 + 2 + 2 = 9$
- Processor $P_3$: Tasks $\{4, 3\} \implies \text{Total Load } L_3 = 4 + 3 = 7$

**LPT Makespan:**
$$\hat{F} = \max(L_1, L_2, L_3) = \max(8, 9, 7) = 9$$

---

#### 3. Gantt Chart for LPT Schedule

```text
Time:    0    1    2    3    4    5    6    7    8    9
         |----|----|----|----|----|----|----|----|----|
P1:      [       Task 5        ][   Task 3   ] .......  (Total: 8)
P2:      [       Task 5        ][ Task 2 ][ Task 2 ]    (Total: 9) <- Makespan
P3:      [     Task 4     ][   Task 3   ] ............  (Total: 7)
         |----|----|----|----|----|----|----|----|----|
```

---

#### 4. Optimal Scheduling

##### Step 1: Lower Bound on Optimal Makespan
- **Total Workload:**
  $$\sum_{i=1}^7 t_i = 5 + 5 + 4 + 3 + 3 + 2 + 2 = 24$$
- **Average Load Bound:**
  $$F^* \ge \left\lceil \frac{\sum t_i}{m} \right\rceil = \left\lceil \frac{24}{3} \right\rceil = 8$$

##### Step 2: Finding a Feasible Partition with Makespan $= 8$
Can we partition the multiset $\{5, 5, 4, 3, 3, 2, 2\}$ into 3 subsets such that each subset sums to exactly $8$?
- Subset 1: $\{5, 3\} \implies 5 + 3 = 8$
- Subset 2: $\{5, 3\} \implies 5 + 3 = 8$
- Subset 3: $\{4, 2, 2\} \implies 4 + 2 + 2 = 8$

All 7 tasks are accounted for, and every processor has a load of exactly $8$.
Since no processor can have a load less than the average load $8$, this schedule is **strictly optimal**:
$$F^* = 8$$

---

#### 5. Gantt Chart for Optimal Schedule

```text
Time:    0    1    2    3    4    5    6    7    8
         |----|----|----|----|----|----|----|----|
P1:      [       Task 5        ][   Task 3   ]          (Total: 8)
P2:      [       Task 5        ][   Task 3   ]          (Total: 8)
P3:      [     Task 4     ][ Task 2 ][ Task 2 ]         (Total: 8)
         |----|----|----|----|----|----|----|----|
```

---

#### 6. Time Difference & Performance Ratio

##### 1. Time Difference:
$$\Delta = \hat{F} - F^* = 9 - 8 = 1 \text{ time unit}$$

##### 2. Relative Error:
$$\frac{\hat{F} - F^*}{F^*} = \frac{9 - 8}{8} = \frac{1}{8} = 12.5\%$$

##### 3. Verification with Graham's Theoretical Bound:
Graham's theorem guarantees:
$$\frac{\hat{F}}{F^*} \le \frac{4}{3} - \frac{1}{3m} = \frac{4}{3} - \frac{1}{9} = \frac{11}{9} \approx 1.2222 \implies \frac{\hat{F} - F^*}{F^*} \le \frac{2}{9} \approx 22.22\%$$
Since our observed relative error of $12.5\%$ is strictly within the $22.22\%$ bound, the result perfectly corroborates the theoretical guarantee.
"""

# ----------------------------------------------------------------------
# 13. algo-2017-q3d
# ----------------------------------------------------------------------
solutions["algo-2017-q3d"] = r"""### Solution: algo-2017-q3d

#### 1. What Do You Mean by Approximation Algorithm?

An **Approximation Algorithm** is a polynomial-time heuristic algorithm developed for $\mathcal{NP}$-hard optimization problems that yields a feasible solution with a **mathematically provable performance guarantee** regarding its proximity to the true optimal solution.

##### Key Elements:
1. **Efficiency:** Runs in polynomial time $O(n^k)$, where $n$ is the input size and $k$ is a constant.
2. **Feasibility:** Every solution generated strictly obeys all problem constraints.
3. **Approximation Ratio ($\rho$):**
   - For a minimization problem (e.g. Makespan Scheduling, Vertex Cover):
     $$\frac{\hat{F}}{F^*} \le \rho \quad (\rho > 1)$$
   - For a maximization problem (e.g. 0/1 Knapsack):
     $$\frac{F^*}{\hat{F}} \le \rho \quad (\rho > 1) \iff \hat{F} \ge \frac{1}{\rho} F^*$$
   where $F^*$ is the optimal value and $\hat{F}$ is the algorithm's output value.

---

#### 2. Why Do We Need Approximation Algorithms?

1. **Intractability of $\mathcal{NP}$-Hard Problems:**
   - Under the assumption that $\mathcal{P} \ne \mathcal{NP}$, no polynomial-time algorithm can solve $\mathcal{NP}$-hard problems to exact optimality.
   - Exact algorithms (brute-force, dynamic programming, backtracking, branch-and-bound) scale exponentially ($O(2^n)$ or $O(n!)$). For realistic input sizes ($n \ge 100$), exact solutions cannot be computed in a human lifetime.
2. **Deterministic Quality Guarantees vs. Heuristics:**
   - While ad-hoc heuristics (such as genetic algorithms or greedy choices without proofs) can produce arbitrary or disastrous errors on worst-case inputs, approximation algorithms provide **provable, bounded worst-case performance guarantees**.
3. **Practical Engineering Trade-Offs:**
   - In production environments (cloud scheduling, logistics, circuit design), obtaining a solution within $1\%$ to $10\%$ of optimality in milliseconds is far more useful and cost-effective than waiting weeks for an exact optimum.
4. **Resilience to Real-World Data Uncertainty:**
   - Because real-world input measurements (travel times, job durations, costs) are inherently noisy estimates, seeking exact mathematical optimality on imprecise data is redundant. Fast approximation algorithms match the precision needs of practical systems.
"""

# ----------------------------------------------------------------------
# 14. algo-2017-q5b
# ----------------------------------------------------------------------
solutions["algo-2017-q5b"] = r"""### Solution: algo-2017-q5b

#### 1. Problem Formulation

- **Processors ($m$):** $m = 3$ identical parallel processors ($P_1, P_2, P_3$).
- **Tasks ($n$):** $n = 7$ independent tasks with processing times:
  $$(t_1, t_2, t_3, t_4, t_5, t_6, t_7) = (5, 2, 2, 4, 3, 5, 3)$$
- **Objective:**
  1. Schedule the tasks using the **Longest Processing Time (LPT)** rule.
  2. Find the makespan $\hat{F}$ of the LPT schedule.
  3. Determine the **optimal schedule** and its makespan $F^*$.
  4. Compute the **time difference** between LPT scheduling and optimal scheduling ($\hat{F} - F^*$).

---

#### 2. LPT (Longest Processing Time) Scheduling

##### Step 1: Sort Tasks in Descending Order
$$\text{Sorted Task Durations: } [5, 5, 4, 3, 3, 2, 2]$$

##### Step 2: Step-by-Step Task Assignment Trace
Each task is assigned greedily to the processor with the minimum current accumulated load. Ties are broken by choosing the processor with the lowest index ($P_1 < P_2 < P_3$).

| Step | Task Duration | Processor Loads $[L_1, L_2, L_3]$ Before Task | Target Processor | Updated Loads $[L_1, L_2, L_3]$ |
| :---: | :---: | :---: | :---: | :---: |
| 1 | **5** | $[0, 0, 0]$ | **$P_1$** (Tie-breaker) | $[5, 0, 0]$ |
| 2 | **5** | $[5, 0, 0]$ | **$P_2$** (Min load = 0) | $[5, 5, 0]$ |
| 3 | **4** | $[5, 5, 0]$ | **$P_3$** (Min load = 0) | $[5, 5, 4]$ |
| 4 | **3** | $[5, 5, 4]$ | **$P_3$** (Min load = 4) | $[5, 5, 7]$ |
| 5 | **3** | $[5, 5, 7]$ | **$P_1$** (Min load = 5, Tie-breaker) | $[8, 5, 7]$ |
| 6 | **2** | $[8, 5, 7]$ | **$P_2$** (Min load = 5) | $[8, 7, 7]$ |
| 7 | **2** | $[8, 7, 7]$ | **$P_2$** (Min load = 7, Tie-breaker) | $[8, 9, 7]$ |

*(Note: Assigning the final task 2 to $P_3$ yields $[8, 7, 9]$, producing the identical makespan of 9).*

##### Step 3: Resulting LPT Allocation
- Processor $P_1$: Tasks $\{5, 3\} \implies L_1 = 8$
- Processor $P_2$: Tasks $\{5, 2, 2\} \implies L_2 = 9$
- Processor $P_3$: Tasks $\{4, 3\} \implies L_3 = 7$

**LPT Makespan:**
$$\hat{F} = \max(8, 9, 7) = 9$$

---

#### 3. ASCII Gantt Chart for LPT Schedule

```text
Time:    0    1    2    3    4    5    6    7    8    9
         |----|----|----|----|----|----|----|----|----|
P1:      [       Task 5        ][   Task 3   ] .......  (Finish: 8)
P2:      [       Task 5        ][ Task 2 ][ Task 2 ]    (Finish: 9) <- Makespan
P3:      [     Task 4     ][   Task 3   ] ............  (Finish: 7)
         |----|----|----|----|----|----|----|----|----|
```

---

#### 4. Optimal Scheduling

##### Step 1: Theoretical Lower Bound
$$\text{Total Processing Time} = 5 + 5 + 4 + 3 + 3 + 2 + 2 = 24$$
$$F^* \ge \left\lceil \frac{24}{3} \right\rceil = 8$$

##### Step 2: Optimal Task Partition
We can partition the tasks into three groups of sum exactly $8$:
- **Processor $P_1$:** $\{5, 3\} \implies 5 + 3 = 8$
- **Processor $P_2$:** $\{5, 3\} \implies 5 + 3 = 8$
- **Processor $P_3$:** $\{4, 2, 2\} \implies 4 + 2 + 2 = 8$

Each processor completes at time 8 with zero idle time. Hence, the optimal makespan is:
$$F^* = 8$$

---

#### 5. ASCII Gantt Chart for Optimal Schedule

```text
Time:    0    1    2    3    4    5    6    7    8
         |----|----|----|----|----|----|----|----|
P1:      [       Task 5        ][   Task 3   ]          (Finish: 8)
P2:      [       Task 5        ][   Task 3   ]          (Finish: 8)
P3:      [     Task 4     ][ Task 2 ][ Task 2 ]         (Finish: 8)
         |----|----|----|----|----|----|----|----|
```

---

#### 6. Time Difference

$$\text{Time Difference } (\Delta) = \hat{F} - F^* = 9 - 8 = 1 \text{ time unit}$$

- **Relative Error:** $\frac{\hat{F} - F^*}{F^*} = \frac{1}{8} = 12.5\%$
- **Graham's Bound for $m = 3$:** $\frac{4}{3} - \frac{1}{9} = \frac{11}{9} \approx 1.2222$ (max allowed error $\le 22.22\%$). The schedule is well within the theoretical guarantee.
"""

# ----------------------------------------------------------------------
# 15. algo-2017-q7c
# ----------------------------------------------------------------------
solutions["algo-2017-q7c"] = r"""### Solution: algo-2017-q7c

#### 1. The Bin Packing Problem: Definition & Concepts

##### Formal Problem Statement
Given an unlimited supply of identical bins, each having a fixed capacity $B$, and a set of $n$ items with weights/sizes $w_1, w_2, \dots, w_n$ (where each $0 < w_i \le B$), the **Bin Packing Problem** seeks to pack all $n$ items into the **minimum number of bins** such that the sum of item weights in any bin does not exceed the capacity $B$.

- **Objective:** Minimize $M$ (the number of bins used) subject to:
  $$\sum_{j \in \text{Bin } k} w_j \le B, \quad \forall k \in \{1, 2, \dots, M\}$$
- **Complexity:** The Bin Packing Problem is $\mathcal{NP}$-hard. In fact, deciding whether items can fit into 2 bins is equivalent to the $\mathcal{NP}$-complete Partition Problem.
- **Example:** For $B = 10$ and items $\{6, 6, 4, 4\}$, packing $\{6, 4\}$ in Bin 1 and $\{6, 4\}$ in Bin 2 uses $M = 2$ bins, which is optimal.

---

#### 2. Given Problem Instance
- **Bin Capacity ($B$):** $B = 10$
- **Items in Arrival Order:**
  $$\text{Items: } [7, 2, 5, 1, 9, 4, 3, 6]$$
- **Number of Items ($n$):** $8$
- **Total Weight of Items:**
  $$\sum_{i=1}^8 w_i = 7 + 2 + 5 + 1 + 9 + 4 + 3 + 6 = 37$$
- **Theoretical Lower Bound on Bins:**
  $$M^* \ge \left\lceil \frac{\sum w_i}{B} \right\rceil = \left\lceil \frac{37}{10} \right\rceil = 4 \text{ bins}$$

---

#### 3. Execution of Bin Packing Heuristics

---

##### (i) First Fit (FF)
- **Rule:** For each item, scan the existing bins from left to right ($B_1, B_2, \dots$) and place the item into the **first bin** that has sufficient remaining space. If no existing bin can hold it, open a new bin.

- **Step-by-Step Trace:**
  1. **Item 7:** Place into $B_1$.
     - $B_1: [7]$, Remaining space $= 10 - 7 = 3$.
  2. **Item 2:** Scan $B_1$: space $3 \ge 2 \implies$ fits into $B_1$.
     - $B_1: [7, 2]$, Remaining space $= 3 - 2 = 1$.
  3. **Item 5:** Scan $B_1$: space $1 < 5$ (does not fit). Open $B_2$.
     - $B_2: [5]$, Remaining space $= 10 - 5 = 5$.
  4. **Item 1:** Scan $B_1$: space $1 \ge 1 \implies$ fits into $B_1$!
     - $B_1: [7, 2, 1]$, Remaining space $= 1 - 1 = 0$ (Full).
  5. **Item 9:** Scan $B_1$ (space 0), scan $B_2$ (space $5 < 9$). Open $B_3$.
     - $B_3: [9]$, Remaining space $= 10 - 9 = 1$.
  6. **Item 4:** Scan $B_1$ (space 0), scan $B_2$: space $5 \ge 4 \implies$ fits into $B_2$!
     - $B_2: [5, 4]$, Remaining space $= 5 - 4 = 1$.
  7. **Item 3:** Scan $B_1$ (space 0), $B_2$ (space 1), $B_3$ (space 1). None can fit 3. Open $B_4$.
     - $B_4: [3]$, Remaining space $= 10 - 3 = 7$.
  8. **Item 6:** Scan $B_1$ (space 0), $B_2$ (space 1), $B_3$ (space 1), $B_4$: space $7 \ge 6 \implies$ fits into $B_4$!
     - $B_4: [3, 6]$, Remaining space $= 7 - 6 = 1$.

- **First Fit Result:** **4 Bins Used** (Optimal!).
  - $B_1: [7, 2, 1]$ (Load = 10, Rem = 0)
  - $B_2: [5, 4]$ (Load = 9, Rem = 1)
  - $B_3: [9]$ (Load = 9, Rem = 1)
  - $B_4: [3, 6]$ (Load = 9, Rem = 1)

---

##### (ii) Best Fit (BF)
- **Rule:** For each item, find the bin that has sufficient remaining space and leaves the **least remaining space** after accommodating the item (i.e. the tightest fit). If no bin can hold it, open a new bin.

- **Step-by-Step Trace:**
  1. **Item 7:** Place into $B_1$.
     - $B_1: [7]$, Rem $= 3$.
  2. **Item 2:** Only $B_1$ has space ($3 \ge 2$, space left after placement $= 1$). Place into $B_1$.
     - $B_1: [7, 2]$, Rem $= 1$.
  3. **Item 5:** $B_1$ has rem 1 (cannot fit). Open $B_2$.
     - $B_2: [5]$, Rem $= 5$.
  4. **Item 1:**
     - Candidate bins: $B_1$ (rem 1, left after placement $= 0$), $B_2$ (rem 5, left after placement $= 4$).
     - Tightest fit is $B_1$ (leaves 0 space). Place into $B_1$.
     - $B_1: [7, 2, 1]$, Rem $= 0$.
  5. **Item 9:** Cannot fit in $B_1$ (0) or $B_2$ (5). Open $B_3$.
     - $B_3: [9]$, Rem $= 1$.
  6. **Item 4:**
     - Candidate bins: $B_2$ has rem $5 \ge 4$ (leaves 1 space). Place into $B_2$.
     - $B_2: [5, 4]$, Rem $= 1$.
  7. **Item 3:** Cannot fit in $B_1$ (0), $B_2$ (1), or $B_3$ (1). Open $B_4$.
     - $B_4: [3]$, Rem $= 7$.
  8. **Item 6:**
     - Cannot fit in $B_1, B_2, B_3$. $B_4$ has rem $7 \ge 6$ (leaves 1 space). Place into $B_4$.
     - $B_4: [3, 6]$, Rem $= 1$.

- **Best Fit Result:** **4 Bins Used** (Optimal!).
  - $B_1: [7, 2, 1]$ (Load = 10, Rem = 0)
  - $B_2: [5, 4]$ (Load = 9, Rem = 1)
  - $B_3: [9]$ (Load = 9, Rem = 1)
  - $B_4: [3, 6]$ (Load = 9, Rem = 1)

---

##### (iii) Next Fit (NF)
- **Rule:** Maintain only **one currently active bin**. If the next item fits into the current bin, place it there. If it does not fit, **close the current bin permanently** and open a brand new bin. Never look back at earlier bins.

- **Step-by-Step Trace:**
  1. **Item 7:** Open $B_1$.
     - $B_1: [7]$, Rem $= 3$.
  2. **Item 2:** Fits into $B_1$ ($2 \le 3$).
     - $B_1: [7, 2]$, Rem $= 1$.
  3. **Item 5:** Does NOT fit into $B_1$ ($5 > 1$). **Close $B_1$**. Open $B_2$.
     - $B_2: [5]$, Rem $= 5$.
  4. **Item 1:** Fits into $B_2$ ($1 \le 5$).
     - $B_2: [5, 1]$, Rem $= 4$.
  5. **Item 9:** Does NOT fit into $B_2$ ($9 > 4$). **Close $B_2$**. Open $B_3$.
     - $B_3: [9]$, Rem $= 1$.
  6. **Item 4:** Does NOT fit into $B_3$ ($4 > 1$). **Close $B_3$**. Open $B_4$.
     - $B_4: [4]$, Rem $= 6$.
  7. **Item 3:** Fits into $B_4$ ($3 \le 6$).
     - $B_4: [4, 3]$, Rem $= 3$.
  8. **Item 6:** Does NOT fit into $B_4$ ($6 > 3$). **Close $B_4$**. Open $B_5$.
     - $B_5: [6]$, Rem $= 4$.

- **Next Fit Result:** **5 Bins Used**.
  - $B_1: [7, 2]$ (Load = 9, Rem = 1)
  - $B_2: [5, 1]$ (Load = 6, Rem = 4)
  - $B_3: [9]$ (Load = 9, Rem = 1)
  - $B_4: [4, 3]$ (Load = 7, Rem = 3)
  - $B_5: [6]$ (Load = 6, Rem = 4)

---

#### 4. Summary Comparison Table

| Heuristic | Bins Required | Bin Contents (Items Packed) | Total Bins Used | Optimality Status |
| :--- | :---: | :--- | :---: | :---: |
| **First Fit (FF)** | $4$ | $B_1: [7, 2, 1], \; B_2: [5, 4], \; B_3: [9], \; B_4: [3, 6]$ | **4** | **Optimal** ($M^* = 4$) |
| **Best Fit (BF)** | $4$ | $B_1: [7, 2, 1], \; B_2: [5, 4], \; B_3: [9], \; B_4: [3, 6]$ | **4** | **Optimal** ($M^* = 4$) |
| **Next Fit (NF)** | $5$ | $B_1: [7, 2], \; B_2: [5, 1], \; B_3: [9], \; B_4: [4, 3], \; B_5: [6]$ | **5** | Suboptimal ($+1$ bin) |

> **Comparative Insight:**
> Both **First Fit** and **Best Fit** achieved the theoretical minimum bound of $4$ bins because they allow backtracking to place smaller items (like item $1$ and item $4$) into remaining gaps of previously opened bins. In contrast, **Next Fit** closed Bin 1 and Bin 2 prematurely, wasting remaining capacities of 1 and 4, which forced the creation of a 5th bin.
"""

# ----------------------------------------------------------------------
# 16. algo-2016-q5c
# ----------------------------------------------------------------------
solutions["algo-2016-q5c"] = r"""### Solution: algo-2016-q5c

#### 1. Problem Formulation

- **Number of Processors ($m$):** $m = 3$ identical parallel processors ($P_1, P_2, P_3$).
- **Number of Tasks ($n$):** $n = 7$ independent tasks.
- **Task Durations:**
  $$(t_1, t_2, t_3, t_4, t_5, t_6, t_7) = (5, 2, 2, 4, 3, 5, 3)$$
- **Objective:**
  1. Schedule the tasks using the **Longest Processing Time (LPT)** heuristic.
  2. Find the resulting LPT makespan $\hat{F}$.
  3. Determine the **optimal schedule** and its makespan $F^*$.
  4. Find the **time difference** between LPT scheduling and optimal scheduling: $\Delta = \hat{F} - F^*$.

---

#### 2. LPT (Longest Processing Time) Scheduling

##### Step 1: Sort Tasks in Descending Order
$$\text{Sorted Task Durations: } [5, 5, 4, 3, 3, 2, 2]$$

##### Step 2: Step-by-Step Task Assignment Trace
At each step, assign the next largest task to the processor currently having the minimum total load (with tie-breaking in favor of the lowest processor index $P_1 < P_2 < P_3$):

| Step | Task Duration | Loads Before Assignment $[L_1, L_2, L_3]$ | Assigned Processor | Loads After Assignment $[L_1, L_2, L_3]$ |
| :---: | :---: | :---: | :---: | :---: |
| 1 | **5** | $[0, 0, 0]$ | **$P_1$** (Tie-breaker) | $[5, 0, 0]$ |
| 2 | **5** | $[5, 0, 0]$ | **$P_2$** (Min load = 0) | $[5, 5, 0]$ |
| 3 | **4** | $[5, 5, 0]$ | **$P_3$** (Min load = 0) | $[5, 5, 4]$ |
| 4 | **3** | $[5, 5, 4]$ | **$P_3$** (Min load = 4) | $[5, 5, 7]$ |
| 5 | **3** | $[5, 5, 7]$ | **$P_1$** (Min load = 5, Tie-breaker) | $[8, 5, 7]$ |
| 6 | **2** | $[8, 5, 7]$ | **$P_2$** (Min load = 5) | $[8, 7, 7]$ |
| 7 | **2** | $[8, 7, 7]$ | **$P_2$** (Min load = 7, Tie-breaker) | $[8, 9, 7]$ |

*(Note: Even if task 7 were assigned to $P_3$ due to the load tie at $7$, the loads would be $[8, 7, 9]$, yielding the exact same makespan of 9).*

##### Step 3: Resulting LPT Schedule & Makespan
- Processor $P_1$: Tasks $\{5, 3\} \implies L_1 = 5 + 3 = 8$
- Processor $P_2$: Tasks $\{5, 2, 2\} \implies L_2 = 5 + 2 + 2 = 9$
- Processor $P_3$: Tasks $\{4, 3\} \implies L_3 = 4 + 3 = 7$

**LPT Makespan:**
$$\hat{F} = \max(8, 9, 7) = 9$$

---

#### 3. Gantt Chart for LPT Schedule

```text
Time:    0    1    2    3    4    5    6    7    8    9
         |----|----|----|----|----|----|----|----|----|
P1:      [       Task 5        ][   Task 3   ] .......  (Total: 8)
P2:      [       Task 5        ][ Task 2 ][ Task 2 ]    (Total: 9) <- Makespan
P3:      [     Task 4     ][   Task 3   ] ............  (Total: 7)
         |----|----|----|----|----|----|----|----|----|
```

---

#### 4. Optimal Scheduling

##### Step 1: Lower Bound on Optimal Makespan
- **Total Workload:**
  $$\sum_{i=1}^7 t_i = 5 + 5 + 4 + 3 + 3 + 2 + 2 = 24$$
- **Average Load Lower Bound:**
  $$F^* \ge \left\lceil \frac{24}{3} \right\rceil = 8$$

##### Step 2: Optimal Task Partition
We can partition the multiset $\{5, 5, 4, 3, 3, 2, 2\}$ into 3 sets that each sum to exactly $8$:
- **Processor $P_1$:** $\{5, 3\} \implies 5 + 3 = 8$
- **Processor $P_2$:** $\{5, 3\} \implies 5 + 3 = 8$
- **Processor $P_3$:** $\{4, 2, 2\} \implies 4 + 2 + 2 = 8$

Since all processors finish at time 8 with zero idle time, the optimal makespan is:
$$F^* = 8$$

---

#### 5. Gantt Chart for Optimal Schedule

```text
Time:    0    1    2    3    4    5    6    7    8
         |----|----|----|----|----|----|----|----|
P1:      [       Task 5        ][   Task 3   ]          (Total: 8)
P2:      [       Task 5        ][   Task 3   ]          (Total: 8)
P3:      [     Task 4     ][ Task 2 ][ Task 2 ]         (Total: 8)
         |----|----|----|----|----|----|----|----|
```

---

#### 6. Time Difference

$$\text{Time Difference } (\Delta) = \hat{F} - F^* = 9 - 8 = 1 \text{ time unit}$$

- **Relative Error:** $\frac{\hat{F} - F^*}{F^*} = \frac{1}{8} = 12.5\%$
- **Theoretical Guarantee (Graham's Bound):**
  $$\frac{\hat{F}}{F^*} \le \frac{4}{3} - \frac{1}{3(3)} = \frac{11}{9} \approx 1.2222 \implies \frac{\hat{F} - F^*}{F^*} \le \frac{2}{9} \approx 22.22\%$$
  The observed error ($12.5\%$) is strictly bounded by Graham's bound.
"""

# ----------------------------------------------------------------------
# Build Final JSON
# ----------------------------------------------------------------------
final_data = {
    "topic_id": 20,
    "keyword": "#ApproximationAndRandomized",
    "solutions": solutions
}

with open(TARGET_FILE, "w", encoding="utf-8") as f:
    json.dump(final_data, f, indent=2, ensure_ascii=False)

print(f"Successfully generated {len(solutions)} solutions in {TARGET_FILE}")
