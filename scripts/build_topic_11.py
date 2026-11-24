import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOLUTIONS_DIR = ROOT / "data" / "solutions" / "algo"
SOLUTIONS_DIR.mkdir(parents=True, exist_ok=True)
OUT_FILE = SOLUTIONS_DIR / "topic_11.json"

solutions = {}

# ==============================================================================
# algo-2023-q7b
# ==============================================================================
solutions["algo-2023-q7b"] = r"""### Solution

#### 1. Introduction and Parallel Divide-and-Conquer Paradigm

The classical sequential **Merge Sort** is an archetype of the **divide-and-conquer** algorithmic paradigm:
1. **Divide:** The input array $A[1 \dots n]$ is split at its midpoint into two disjoint subarrays, $A[1 \dots \lfloor n/2 \rfloor]$ and $A[\lfloor n/2 \rfloor + 1 \dots n]$.
2. **Conquer:** The two subarrays are sorted recursively.
3. **Combine (Merge):** The two sorted subarrays are merged into a single sorted array of size $n$ using a two-pointer linear scan in $\Theta(n)$ sequential time.

The sequential recurrence relation is:
$$T(n) = 2T(n/2) + \Theta(n) \implies T(n) = \Theta(n \log n)$$

##### Opportunities for Parallelism
The divide-and-conquer strategy naturally lends itself to parallelization because the two recursive subproblems generated in the **Conquer** step operate on **completely disjoint sets of memory locations**:
- Sorting the left subarray $A[1 \dots n/2]$ has zero data dependency on sorting the right subarray $A[n/2 + 1 \dots n]$.
- Consequently, both recursive sorting calls can be spawned concurrently on separate processors or processing threads without requiring any synchronization or communication during their recursive execution.

---

#### 2. Parallel Merge Sort Algorithm and Processor Allocation

##### A. Recursive Task Decomposition and Processor Mapping
Consider a parallel machine with $p$ processors, labeled $P_0, P_1, \dots, P_{p-1}$ (where $p = 2^k$):
- **Level 0 (Root, array size $n$):** Assigned initially to processor $P_0$.
- **Level 1 (Subarrays of size $n/2$):** Processor $P_0$ retains the left half $A[1 \dots n/2]$ and spawns a parallel task on processor $P_{p/2}$ to sort the right half $A[n/2 + 1 \dots n]$.
- **Level 2 (Subarrays of size $n/4$):** 
  - $P_0$ retains $A[1 \dots n/4]$ and delegates $A[n/4 + 1 \dots n/2]$ to $P_{p/4}$.
  - $P_{p/2}$ retains $A[n/2 + 1 \dots 3n/4]$ and delegates $A[3n/4 + 1 \dots n]$ to $P_{3p/4}$.
- **Level $\log_2 p$ (Subarrays of size $n/p$):** All $p$ processors ($P_0, P_1, \dots, P_{p-1}$) are actively executing in parallel, each holding a contiguous subproblem of size $n/p$.

```text
Processor Allocation Tree (for p = 8 processors, n elements):

Level 0:                      [ P0: n elements ]
                                /              \
Level 1:             [ P0: n/2 ]                [ P4: n/2 ]
                     /         \                /         \
Level 2:      [ P0: n/4 ]   [ P2: n/4 ]   [ P4: n/4 ]   [ P6: n/4 ]
               /      \       /      \     /      \       /      \
Level 3:     [P0]    [P1]   [P2]    [P3]  [P4]    [P5]   [P6]    [P7]
            (n/8)   (n/8)   (n/8)   (n/8) (n/8)   (n/8)  (n/8)   (n/8)
```

##### B. Parallel Algorithm Pseudocode
```text
Algorithm ParallelMergeSort(A, low, high, P_avail):
Input: Array A, subrange indices low and high, available processors P_avail
Output: Sorted subrange A[low ... high]

1. if low >= high then
2.     return
3. if P_avail <= 1 then
4.     SequentialMergeSort(A, low, high)   // Sequential base case
5.     return
6.
7. mid = floor((low + high) / 2)
8. spawn ParallelMergeSort(A, low, mid, floor(P_avail / 2))
9. ParallelMergeSort(A, mid + 1, high, P_avail - floor(P_avail / 2))
10. sync                                   // Barrier: wait for both subproblems
11. ParallelMerge(A, low, mid, high)
```

---

#### 3. Parallelizing the Merge Step (Overcoming the Serial Bottleneck)

If the merge step is performed sequentially using a standard two-pointer algorithm:
- Merging two subarrays of size $n/2$ takes $c \cdot n$ sequential steps.
- Even if the two recursive sorting calls take negligible time, the merge step alone imposes a critical path (span) of:
  $$T_\infty(n) = T_\infty(n/2) + \Theta(n) \implies T_\infty(n) = \Theta(n)$$
- A span of $\Theta(n)$ means that **no matter how many processors are available, the algorithm can never run faster than $O(n)$**.

To achieve genuine poly-logarithmic parallel execution time, the **Merge step itself must be parallelized**.

##### CREW PRAM Parallel Merge (Dual Binary Search Ranking)
Consider merging two sorted subarrays $L[1 \dots m]$ and $R[1 \dots m]$ (where $2m = n$) into an output array $M[1 \dots n]$ using $n$ processors:
1. Assign one processor to each element of $L$ and one processor to each element of $R$.
2. **For each element $L[i]$ (Processor $i$):**
   - Perform a binary search on array $R$ to find the number of elements in $R$ that are strictly smaller than $L[i]$. Let this count be $k$.
   - The final sorted rank (destination index) of $L[i]$ in the merged array $M$ is precisely:
     $$\text{rank}(L[i]) = i + k$$
   - Place $L[i]$ directly into $M[i + k]$.
3. **For each element $R[j]$ (Processor $m + j$):**
   - Perform a binary search on array $L$ to find the number of elements in $L$ that are less than or equal to $R[j]$. Let this count be $l$.
   - The final sorted rank of $R[j]$ in the merged array $M$ is precisely:
     $$\text{rank}(R[j]) = j + l$$
   - Place $R[j]$ directly into $M[j + l]$.
4. **Complexity of Parallel Merge:**
   - Because all $n$ processors concurrently perform independent binary searches of size $m \le n$, and reads do not conflict (Concurrent Read Exclusive Write — CREW PRAM), this step runs in:
     $$T_{\text{merge}}(n) = O(\log n) \text{ time}$$
   - Writing to array $M$ takes $O(1)$ time since all destination indices are unique and mutually disjoint.

---

#### 4. Performance Analysis with Multiple Processors

##### A. Work and Span (Depth) Formalism
In modern parallel algorithm analysis, performance is characterized by:
- **Work ($T_1$):** Total execution time on a single processor (sum of all operations).
- **Span ($T_\infty$):** The length of the critical path (longest chain of sequential dependencies).

1. **Work Analysis:**
   $$W(n) = 2 W(n/2) + O(n)$$
   By the Master Theorem (Case 2):
   $$W(n) = O(n \log n)$$
   The total work matches that of the optimal sequential merge sort.

2. **Span Analysis (with Parallel Merge):**
   Since both recursive calls execute simultaneously and the merge takes $O(\log n)$ time:
   $$T_\infty(n) = T_\infty(n/2) + O(\log n)$$
   Expanding the recurrence:
   $$T_\infty(n) = \sum_{k=1}^{\log_2 n} O(\log(n/2^k)) = O(\log^2 n)$$

##### B. Performance on $p$ Processors (Brent's Theorem)
By **Brent's Scheduling Theorem**, an algorithm with work $W$ and span $T_\infty$ scheduled on $p$ processors achieves running time:
$$T_p \le \frac{W - T_\infty}{p} + T_\infty = O\left(\frac{n \log n}{p} + \log^2 n\right)$$

- **Case 1: Fully Parallel / Fine-Grained Model ($p = n$ processors on PRAM):**
  $$T_n = O\left(\frac{n \log n}{n} + \log^2 n\right) = O(\log^2 n)$$
  The algorithm sorts $n$ elements in $O(\log^2 n)$ time.

- **Case 2: Scalable / Coarse-Grained Model ($p \ll n$ processors):**
  When $p$ is fixed and significantly smaller than $n$ (the practical scenario in modern multicore architectures):
  1. **Phase 1 (Local Sort):** The input array is divided into $p$ equal sub-arrays of size $n/p$. Each processor independently sorts its sub-array using sequential merge sort:
     $$T_{\text{local}} = O\left(\frac{n}{p} \log \frac{n}{p}\right)$$
  2. **Phase 2 (Parallel Merging Tree):** The $p$ sorted lists are merged pairwise along a binary reduction tree of height $\log_2 p$:
     - With parallel merge at each tree level:
       $$T_{\text{tree}} = O\left(\frac{n}{p} \log p + \log^2 p\right)$$
  3. **Total Parallel Runtime:**
     $$T_p = O\left(\frac{n \log n}{p} + \log^2 n\right)$$

##### C. Speedup and Efficiency
- **Speedup ($S_p$):**
  $$S_p = \frac{T_1}{T_p} = \frac{\Theta(n \log n)}{O\left(\frac{n \log n}{p} + \log^2 n\right)} = \frac{p}{1 + O\left(\frac{p \log n}{n}\right)}$$
- **Efficiency ($E_p$):**
  $$E_p = \frac{S_p}{p} = \frac{1}{1 + O\left(\frac{p \log n}{n}\right)}$$

##### D. Scalability and Cost-Optimality Condition
- An algorithm is **cost-optimal** if the processor-time product equals the sequential time complexity: $p \cdot T_p = \Theta(T_1)$, meaning $E_p = \Theta(1)$.
- From the efficiency expression, as long as:
  $$\frac{p \log n}{n} \le c \implies n = \Omega(p \log p)$$
  the parallel algorithm achieves **linear speedup ($S_p \approx p$)** and **optimal efficiency ($E_p \approx 100\%$)**.
- When $p$ grows disproportionately large relative to $n$ ($p \approx n$), the span term $\log^2 n$ dominates, causing efficiency to drop to $O(1 / \log n)$.
"""

# ==============================================================================
# algo-2021-q2c
# ==============================================================================
solutions["algo-2021-q2c"] = r"""### Solution

#### 1. What Do You Mean by Parallel Algorithm?

##### A. Formal Definition
In computer science, a **parallel algorithm** (or concurrent algorithm), as opposed to a traditional sequential (or serial) algorithm, is an algorithm designed to execute concurrently across multiple processing devices (such as CPU cores, processors, or distributed cluster nodes). The computation is decomposed into smaller, concurrent subproblems or tasks that run simultaneously; their partial solutions are subsequently communicated, synchronized, and combined at the end to produce the correct overall result *(Lecture 11, Slide 4 & 48)*.

##### B. Five Foundational Elements of a Parallel Algorithm (Lecture 11, Slide 5)
Every parallel algorithm is characterized by five core components:
1. **Tasks (Concurrency Units):** Pieces of computation into which the overall problem is decomposed that can be executed simultaneously.
2. **Processes and Mapping:** The assignment of concurrent tasks to processes, and the subsequent mapping of processes to physical processing elements.
3. **Data Distribution:** The systematic partitioning and allocation of input, intermediate, and output data structures across the memories of different processors.
4. **Data Access Management & Interaction:** Mechanisms governing how processing units access shared data or exchange messages (capturing data dependencies via task-interaction graphs).
5. **Synchronization:** Coordination protocols (such as barriers, mutexes, condition variables, or message-passing handshakes) ensuring correct temporal ordering at critical milestones during execution.

##### C. Architectural Execution Models
Parallel algorithms are analyzed under two primary computing models:
- **Shared Memory Model (PRAM — Parallel Random Access Machine):** All processors share a common global address space. Variations depend on concurrent read/write permissions:
  - **EREW (Exclusive Read Exclusive Write):** The most restrictive model.
  - **CREW (Concurrent Read Exclusive Write):** Multiple processors may read simultaneously; writes are exclusive.
  - **CRCW (Concurrent Read Concurrent Write):** Both concurrent reads and writes are permitted (with conflict resolution strategies: Common, Arbitrary, or Priority).
- **Distributed Memory Model (Message Passing / MPI):** Each processor possesses its own local memory, communicating with other processors strictly via explicit message passing across an interconnection network (e.g., hypercube, mesh, or star topology).

---

#### 2. Why Do We Need Parallel Algorithms?

Parallel algorithms are essential due to fundamental physical hardware constraints, explosive data growth, and computational latency demands:

##### 1. Breakdown of Dennard Scaling and the "Frequency Wall"
- For decades, sequential algorithms benefited automatically from hardware advances without algorithmic modifications because chip manufacturers doubled clock frequencies every 18 months by shrinking transistor gate lengths (Dennard scaling).
- Around 2005, physical limits were reached: dynamic power dissipation in CMOS circuits is governed by:
  $$P = \alpha \cdot C \cdot V^2 \cdot f$$
  where $C$ is capacitance, $V$ is supply voltage, and $f$ is clock frequency. Because voltage could no longer be reduced without causing quantum tunneling and gate leakage currents, increasing frequency caused unsustainable thermal dissipation (the "Power Wall").
- As single-core clock frequencies plateaued in the 3.0–5.0 GHz range, microprocessor manufacturers shifted to **multicore and manycore architectures** (e.g., modern CPUs with 16–128 cores and GPUs with thousands of compute cores).
- **The Imperative:** Sequential algorithms execute on only a **single core**, leaving the remaining 95%+ of modern chip hardware completely unutilized. Parallel algorithms are mandatory to harness the actual processing power of contemporary hardware.

##### 2. Taming the Massive Scale of "Big Data"
- Modern applications operate on petabyte- and exabyte-scale datasets (e.g., global web search indexing, training large deep learning neural networks, genomic sequence alignment, particle physics simulations at CERN).
- A linear-time sequential algorithm ($O(n)$) operating on $n = 10^{15}$ data elements would require weeks or months to terminate on a single processor. Parallel algorithms distribute the workload across thousands of nodes, completing the computation in minutes or hours.

##### 3. Ultra-Low Latency for Time-Critical and Real-Time Systems
- Many computational challenges possess strict real-time deadlines where late solutions are useless:
  - **Numerical Weather Prediction & Climate Modeling:** Forecasting a tornado or hurricane trajectory must terminate hours before the weather event occurs.
  - **Autonomous Vehicle Navigation & Computer Vision:** Object detection and sensor fusion algorithms must process incoming lidar and camera streams in under 10 milliseconds to actuate brakes safely.
  - **High-Frequency Financial Trading:** Algorithmic order matching and risk analysis must terminate within microseconds.

##### 4. Overcoming Physical Memory Capacity and Bandwidth Limits
- A single workstation is physically constrained by its motherboard's maximum RAM capacity (e.g., 64 GB to 1 TB).
- Large-scale simulations (e.g., finite element fluid dynamics, whole-brain neural simulations) require tens of terabytes of memory.
- Parallel algorithms running on distributed-memory clusters aggregate the physical RAM of thousands of compute nodes, keeping entire multi-terabyte datasets directly in high-speed RAM and eliminating catastrophic disk swapping (thrashing).

##### 5. Energy and Power Efficiency
- It is significantly more energy-efficient to perform a computation using multiple low-frequency, low-voltage cores running in parallel than using a single overpowered, overclocked core.
- Because power scales quadratically with voltage ($P \propto V^2 f$), four cores running at frequency $f/2$ can deliver comparable overall computational throughput while consuming a fraction of the electrical energy required by one core running at frequency $2f$.

---

#### 3. Summary Comparison: Sequential vs. Parallel Algorithms

| Dimension | Sequential (Serial) Algorithms | Parallel Algorithms |
| :--- | :--- | :--- |
| **Execution Flow** | Strictly ordered sequence of instructions on one core | Multiple concurrent execution paths across multiple cores |
| **Resource Utilization** | Utilizes only 1 processor; rest of system remains idle | Fully engages multicore CPUs, GPUs, and distributed clusters |
| **Performance Metric** | Time complexity $T(n)$, space complexity $S(n)$ | Speedup $S_p$, Efficiency $E_p$, Work $W$, Span (Depth) $T_\infty$ |
| **Hardware Bottleneck** | Limited by CPU clock speed and single memory channel | Limited by inter-processor communication, synchronization & latency |
| **Complexity Focus** | Minimizing total operational steps | Minimizing critical path length and communication overhead |
"""

# ==============================================================================
# algo-2020-q6a
# ==============================================================================
solutions["algo-2020-q6a"] = r"""### Solution

#### 1. The Prefix Computation Problem (Prefix Sum / Scan)

Let $\Sigma$ be a mathematical domain closed under a binary associative operator $\oplus$ (such as addition $+$, multiplication $\times$, minimum $\min$, or boolean operations $\land, \lor$).
- **Associativity Property:** For any $x, y, z \in \Sigma$:
  $$((x \oplus y) \oplus z) = (x \oplus (y \oplus z))$$
- **Unit-Time Computability:** Computing $a \oplus b$ requires $O(1)$ sequential operations.
- **Problem Statement:** Given an input sequence of $n$ elements:
  $$X = \langle x_1, x_2, x_3, \dots, x_n \rangle$$
  compute the sequence of $n$ prefix values:
  $$Y = \langle y_1, y_2, y_3, \dots, y_n \rangle$$
  where each output element $y_i$ is defined as:
  $$y_i = \bigoplus_{j=1}^i x_j = x_1 \oplus x_2 \oplus \dots \oplus x_i \quad (1 \le i \le n)$$

##### Sequential Baseline
A standard sequential loop computes the prefixes iteratively:
$$y_1 = x_1, \quad y_i = y_{i-1} \oplus x_i \quad (i = 2, \dots, n)$$
This takes $T^*(n) = n - 1 = \Theta(n)$ operations and $\Theta(n)$ sequential time.

---

#### 2. Why the Naive Parallel Divide-and-Conquer Algorithm is Not Work-Optimal

A naive divide-and-conquer parallel prefix algorithm (*Lecture 11, Slides 53–55 / Horowitz-Sahni Algorithm 13.2*) uses $p = n$ processors:
1. Divide input into two halves of size $n/2$.
2. Recursively compute prefixes of both halves in parallel: $y_1 \dots y_{n/2}$ and $y_{n/2+1} \dots y_n$.
3. Update the second half in parallel in $O(1)$ time by adding $y_{n/2}$ to each element using concurrent reads (CREW PRAM):
   $$y_k' = y_{n/2} \oplus y_k \quad (n/2 < k \le n)$$

- **Parallel Running Time:**
  $$T(n) = T(n/2) + O(1) \implies T(n) = O(\log n)$$
- **Total Work (Cost):**
  $$\text{Work} = \text{Processors} \times \text{Time} = n \times O(\log n) = O(n \log n)$$
- **Efficiency:**
  $$E_n = \frac{T^*(n)}{n \cdot T(n)} = \frac{O(n)}{O(n \log n)} = O\left(\frac{1}{\log n}\right) \to 0 \quad \text{as } n \to \infty$$
**Flaw:** This naive algorithm is **not work-optimal** (it performs $\log n$ times more total operations than the optimal sequential algorithm).

---

#### 3. The Work-Optimal Logarithmic Time Algorithm (Lecture 11, Slides 56–58)

To make the algorithm **work-optimal**, we apply the principle of **coarsening / Brent's theorem**: instead of allocating $n$ processors, we allocate strictly:
$$p = \frac{n}{\log_2 n} \text{ processors}$$
Each processor is assigned a contiguous block of $\log_2 n$ elements.

The algorithm proceeds in **three distinct phases**:

##### Step 1: Local Prefix Computation (Concurrent Local Phase)
- Processor $i$ ($1 \le i \le \frac{n}{\log n}$) is assigned the block of $\log n$ elements:
  $$B_i = \langle x_{(i-1)\log n + 1}, x_{(i-1)\log n + 2}, \dots, x_{i \log n} \rangle$$
- Each processor independently and sequentially computes the prefix sums of its assigned $\log n$ elements:
  $$z_{(i-1)\log n + k} = \bigoplus_{j=1}^k x_{(i-1)\log n + j} \quad (1 \le k \le \log n)$$
- **Complexity of Step 1:**
  - Sequential work per processor: $O(\log n)$ operations.
  - Since all $p = \frac{n}{\log n}$ processors run simultaneously:
    $$T_{\text{step 1}} = O(\log n) \text{ time}, \quad W_{\text{step 1}} = \frac{n}{\log n} \times O(\log n) = O(n) \text{ work}$$

##### Step 2: Global Prefix Computation on Block Totals
- Observe that the last element computed by processor $i$ in Step 1, namely $z_{i \log n}$, equals the total sum of all elements in block $B_i$.
- Extract these $m = \frac{n}{\log n}$ block totals:
  $$S = \langle s_1, s_2, \dots, s_{n/\log n} \rangle \quad \text{where } s_i = z_{i \log n}$$
- The $p = \frac{n}{\log n}$ processors collectively run the recursive logarithmic-time prefix algorithm (*Algorithm 13.2*) on this reduced sequence of size $m = \frac{n}{\log n}$.
- Let the resulting prefix sums of block totals be:
  $$W = \langle w_{\log n}, w_{2\log n}, \dots, w_n \rangle \quad \text{where } w_{i\log n} = \bigoplus_{k=1}^i s_k$$
- **Complexity of Step 2:**
  - Running Algorithm 13.2 on $m = \frac{n}{\log n}$ elements using $m$ processors takes:
    $$T_{\text{step 2}} = O(\log m) = O\left(\log \frac{n}{\log n}\right) = O(\log n) \text{ time}$$
  - Total work:
    $$W_{\text{step 2}} = m \times O(\log m) = \frac{n}{\log n} \times O(\log n) = O(n) \text{ work}$$

##### Step 3: Local Block Updates (Concurrent Broadcast Phase)
- The global prefix sums are finalized by incorporating the sum of all preceding blocks:
  - **Processor 1:** Outputs its locally computed values without modification:
    $$y_k = z_k \quad (1 \le k \le \log n)$$
  - **Processors $i = 2, 3, \dots, \frac{n}{\log n}$:** Processor $i$ adds the accumulated prefix sum of all preceding blocks ($w_{(i-1)\log n}$) to each of its local prefix values:
    $$y_{(i-1)\log n + k} = w_{(i-1)\log n} \oplus z_{(i-1)\log n + k} \quad (1 \le k \le \log n)$$
- **Complexity of Step 3:**
  - Each processor performs $\log n$ additions sequentially.
  - Concurrently executed across all $p$ processors:
    $$T_{\text{step 3}} = O(\log n) \text{ time}, \quad W_{\text{step 3}} = \frac{n}{\log n} \times O(\log n) = O(n) \text{ work}$$

---

#### 4. Work-Optimality and Complexity Proof

$$\text{Total Parallel Time: } T_p(n) = T_{\text{step 1}} + T_{\text{step 2}} + T_{\text{step 3}} = O(\log n) + O(\log n) + O(\log n) = O(\log n)$$

$$\text{Total Processors: } p = \frac{n}{\log n}$$

$$\text{Total Work (Cost): } C(n) = p \times T_p(n) = \frac{n}{\log n} \times O(\log n) = O(n)$$

##### Formal Definition of Work-Optimality:
A parallel algorithm is **work-optimal** (or cost-optimal) if its processor-time product matches the time complexity of the fastest known sequential algorithm:
$$C(n) = p \cdot T_p(n) = \Theta(T^*(n)) = \Theta(n)$$
- Here, $C(n) = O(n)$ and $T^*(n) = \Theta(n)$.
- Parallel Efficiency:
  $$E_p = \frac{T^*(n)}{p \cdot T_p(n)} = \frac{\Theta(n)}{\Theta(n)} = \Theta(1) = 100\%$$
Thus, the algorithm achieves the **theoretical minimum possible running time $O(\log n)$** while maintaining **optimal $O(n)$ work**.

---

#### 5. Concrete Step-by-Step Example (Lecture 11, Slides 57–58)

Let the input array be of size $n = 16$ with addition ($\oplus = +$):
$$X = \langle 5, 12, 8, 6, \; 3, 9, 11, 12, \; 1, 5, 6, 7, \; 10, 4, 3, 5 \rangle$$

Here:
- $n = 16$
- Block size $= \log_2 n = \log_2 16 = 4$
- Number of processors:
  $$p = \frac{n}{\log_2 n} = \frac{16}{4} = 4 \text{ processors } (P_1, P_2, P_3, P_4)$$

##### Step-by-Step Trace:

| Step | Processor 1 ($P_1$) | Processor 2 ($P_2$) | Processor 3 ($P_3$) | Processor 4 ($P_4$) |
| :--- | :--- | :--- | :--- | :--- |
| **Initial Allocation** | $x_1 \dots x_4$: `[5, 12, 8, 6]` | $x_5 \dots x_8$: `[3, 9, 11, 12]` | $x_9 \dots x_{12}$: `[1, 5, 6, 7]` | $x_{13} \dots x_{16}$: `[10, 4, 3, 5]` |
| **Step 1: Local Prefixes** | `[5, 17, 25, 31]` | `[3, 12, 23, 35]` | `[1, 6, 12, 19]` | `[10, 14, 17, 22]` |
| **Local Block Totals ($s_i$)** | $s_1 = 31$ | $s_2 = 35$ | $s_3 = 19$ | $s_4 = 22$ |

##### Step 2: Global Prefix on Block Totals:
Input block totals: $\langle 31, 35, 19, 22 \rangle$
- $w_1 = 31$
- $w_2 = 31 + 35 = 66$
- $w_3 = 66 + 19 = 85$
- $w_4 = 85 + 22 = 107$
Result of Step 2: $W = \langle 31, 66, 85, 107 \rangle$

##### Step 3: Local Update Phase:
- **Processor 1:** No update needed. Outputs `[5, 17, 25, 31]`.
- **Processor 2:** Adds $w_1 = 31$ to each element of its local prefix array:
  $$31 + [3, 12, 23, 35] \longrightarrow [34, 43, 54, 66]$$
- **Processor 3:** Adds $w_2 = 66$ to each element of its local prefix array:
  $$66 + [1, 6, 12, 19] \longrightarrow [67, 72, 78, 85]$$
- **Processor 4:** Adds $w_3 = 85$ to each element of its local prefix array:
  $$85 + [10, 14, 17, 22] \longrightarrow [95, 99, 102, 107]$$

```text
Visual Tree Flow of the Work-Optimal Algorithm:

[P1: 5, 12, 8, 6]      [P2: 3, 9, 11, 12]      [P3: 1, 5, 6, 7]      [P4: 10, 4, 3, 5]
        │                       │                      │                     │
        ▼                       ▼                      ▼                     ▼
 (5, 17, 25, 31)         (3, 12, 23, 35)        (1, 6, 12, 19)        (10, 14, 17, 22)
        │                       │                      │                     │
        └───────────────┬───────┴──────────────┬───────┴─────────────┘
                        ▼                      ▼
              Local Sums: [31,        35,            19,            22]
                                      │
                               (Step 2: Tree Scan)
                                      ▼
             Global Sums: [31,        66,            85,           107]
                        │             │              │              │
               (None)   │   (+31)     │    (+66)     │    (+85)     │
                 ┌──────┘      ┌──────┘       ┌──────┘       ┌──────┘
                 ▼             ▼              ▼              ▼
           5, 17, 25, 31  34, 43, 54, 66 67, 72, 78, 85 95, 99, 102, 107
```

##### Final Output:
$$Y = \langle 5, 17, 25, 31, 34, 43, 54, 66, 67, 72, 78, 85, 95, 99, 102, 107 \rangle$$
"""

# ==============================================================================
# algo-2018-q4c
# ==============================================================================
solutions["algo-2018-q4c"] = r"""### Solution

#### Part 1: Why Do We Need Process Mapping in Parallel Algorithms?

##### 1. Conceptual Distinction: Tasks vs. Processes vs. Processors (Lecture 11, Slide 25)
- **Tasks:** Fine-grained units of computational work obtained by decomposing a problem.
- **Processes:** Logical processing entities (or software execution threads) representing a collection of tasks and their associated data.
- **Processors:** Physical hardware computing elements (CPU cores, execution units).

In almost all non-trivial parallel algorithms, the number of decomposed tasks vastly exceeds the number of physical processors available ($|V_{\text{tasks}}| \gg p$). Furthermore, modern operating systems and programming models do not support the static binding of millions of tiny individual tasks directly to physical hardware execution units. Therefore, tasks must first be aggregated into **processes**, which are then mapped onto **physical processors**.

##### 2. Core Reasons and Criteria for Process Mapping (Lecture 11, Slides 26–28)
An appropriate mapping strategy must satisfy three competing objectives:

1. **Maximizing Concurrency & Load Balancing (Task-Dependency Graph):**
   - Independent tasks (tasks with no direct causal dependency) must be mapped to distinct processes so they can execute simultaneously.
   - The total computational workload must be evenly distributed across all processes at every execution phase to minimize **idle time** (preventing the scenario where one process is overwhelmed while others sit idle).

2. **Minimizing Completion Time (Critical Path Scheduling):**
   - The task-dependency graph determines the **critical path** (the longest directed path of sequential tasks).
   - Mapping ensures that processes are immediately available to execute tasks along the critical path as soon as their preceding tasks terminate, thereby minimizing overall execution makespan.

3. **Minimizing Inter-Process Communication & Synchronization (Task-Interaction Graph):**
   - Tasks that frequently interact (e.g., tasks where the output of one task is consumed by another, or tasks reading shared intermediate arrays) incur severe performance penalties if mapped to distant processors due to bus contention and network latency.
   - Mapping assigns tasks with high mutual data interaction onto the **same process** or topologically adjacent physical processors, maximizing cache locality and minimizing expensive cross-node message passing.

---

#### Part 2: Intermediate Data Decomposition Principle (Lecture 11, Slides 42–45)

**Intermediate data decomposition** is applicable to computations structured in multiple successive stages, where the outputs of one stage serve as intermediate inputs to subsequent stages.
- If we use standard **output data decomposition** on the product of two $2 \times 2$ block matrices, only the 4 final block elements $C_{i,j}$ are partitioned, yielding a maximum degree of concurrency of strictly **4**.
- By contrast, **intermediate data decomposition** partitions the generation of the intermediate product terms ($A_{i,k} \cdot B_{k,j}$), yielding $2 \times 2 \times 2 = 8$ concurrent multiplication tasks in Stage 1, effectively doubling the degree of concurrency!

---

#### Part 3: Task Decomposition for the Given Operation

The mathematical operation to be computed is:
$$\left[ \left( \begin{pmatrix} A_{1,1} & A_{1,2} \\ A_{2,1} & A_{2,2} \end{pmatrix} \times \begin{pmatrix} B_{1,1} & B_{1,2} \\ B_{2,1} & B_{2,2} \end{pmatrix} \right) + \begin{pmatrix} C_{1,1} & C_{1,2} \\ C_{2,1} & C_{2,2} \end{pmatrix} \right]^T = \begin{pmatrix} D_{1,1} & D_{1,2} \\ D_{2,1} & D_{2,2} \end{pmatrix}$$

Let:
1. $P = A \times B$ (Matrix multiplication)
2. $S = P + C$ (Matrix addition)
3. $D = S^T$ (Matrix transpose)

##### Stage 1: Generation of Intermediate Products ($M_{k, i, j} = A_{i, k} \cdot B_{k, j}$)
Using intermediate data decomposition, the matrix multiplication decomposes into $2^3 = 8$ independent block matrix multiplications:
- **Task 01:** $M_{1, 1, 1} = A_{1, 1} \cdot B_{1, 1}$
- **Task 02:** $M_{2, 1, 1} = A_{1, 2} \cdot B_{2, 1}$
- **Task 03:** $M_{1, 1, 2} = A_{1, 1} \cdot B_{1, 2}$
- **Task 04:** $M_{2, 1, 2} = A_{1, 2} \cdot B_{2, 2}$
- **Task 05:** $M_{1, 2, 1} = A_{2, 1} \cdot B_{1, 1}$
- **Task 06:** $M_{2, 2, 1} = A_{2, 2} \cdot B_{2, 1}$
- **Task 07:** $M_{1, 2, 2} = A_{2, 1} \cdot B_{1, 2}$
- **Task 08:** $M_{2, 2, 2} = A_{2, 2} \cdot B_{2, 2}$

##### Stage 2: Summation of Intermediate Products ($P_{i, j} = M_{1, i, j} + M_{2, i, j}$)
Summing pairs of intermediate products yields the 4 blocks of matrix $P$:
- **Task 09:** $P_{1, 1} = M_{1, 1, 1} + M_{2, 1, 1}$ (depends on Task 01, 02)
- **Task 10:** $P_{1, 2} = M_{1, 1, 2} + M_{2, 1, 2}$ (depends on Task 03, 04)
- **Task 11:** $P_{2, 1} = M_{1, 2, 1} + M_{2, 2, 1}$ (depends on Task 05, 06)
- **Task 12:** $P_{2, 2} = M_{1, 2, 2} + M_{2, 2, 2}$ (depends on Task 07, 08)

##### Stage 3: Matrix Addition with $C$ ($S_{i, j} = P_{i, j} + C_{i, j}$)
Adding matrix $C$ yields intermediate sum matrix $S$:
- **Task 13:** $S_{1, 1} = P_{1, 1} + C_{1, 1}$ (depends on Task 09)
- **Task 14:** $S_{1, 2} = P_{1, 2} + C_{1, 2}$ (depends on Task 10)
- **Task 15:** $S_{2, 1} = P_{2, 1} + C_{2, 1}$ (depends on Task 11)
- **Task 16:** $S_{2, 2} = P_{2, 2} + C_{2, 2}$ (depends on Task 12)

##### Stage 4: Matrix Transposition ($D = S^T$)
The transpose operation swaps the off-diagonal block entries ($D_{i, j} = S_{j, i}$):
- **Task 17:** $D_{1, 1} = S_{1, 1}$ (depends on Task 13)
- **Task 18:** $D_{1, 2} = S_{2, 1}$ (depends on Task 15 — off-diagonal swap)
- **Task 19:** $D_{2, 1} = S_{1, 2}$ (depends on Task 14 — off-diagonal swap)
- **Task 20:** $D_{2, 2} = S_{2, 2}$ (depends on Task 16)

---

#### Part 4: Task-Dependency Graph

```text
Task-Dependency Graph:

Stage 1 (Intermediate Multiplications):
 [Task 01]   [Task 02]     [Task 03]   [Task 04]     [Task 05]   [Task 06]     [Task 07]   [Task 08]
     \           /             \           /             \           /             \           /
      ▼         ▼               ▼         ▼               ▼         ▼               ▼         ▼
Stage 2 (Summing Products):
       [Task 09]                 [Task 10]                 [Task 11]                 [Task 12]
           │                         │                         │                         │
           ▼                         ▼                         ▼                         ▼
Stage 3 (Adding Matrix C):
       [Task 13]                 [Task 14]                 [Task 15]                 [Task 16]
           │                         │                         │                         │
           ▼                         │                         │                         ▼
Stage 4 (Transposition Swap):        │                         │
       [Task 17]                     │                         │                     [Task 20]
      (= D_{1,1})                    └───────────┐ ┌───────────┘                    (= D_{2,2})
                                                 ▼ ▼
                                         [Task 18]   [Task 19]
                                        (= D_{1,2}) (= D_{2,1})
```

---

#### Part 5: Process Mapping Strategy

To minimize inter-process communication while ensuring maximum load balance, we map the 20 tasks to **4 processes** ($P_0, P_1, P_2, P_3$).
- Each process $P_k$ is assigned the two intermediate multiplication tasks whose sum contributes to one block position.
- This guarantees that **Stage 2 additions require ZERO inter-process communication**!
- Communication is only incurred in Stage 4 for the off-diagonal transpose swap between $P_1$ and $P_2$.

##### Optimal Process Mapping Schedule:

| Process | Stage 1 (Multiplications) | Stage 2 (Summing Products) | Stage 3 (Adding Matrix $C$) | Stage 4 (Transposition) | Communication Required |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **$P_0$** | Task 01: $M_{1,1,1} = A_{1,1}B_{1,1}$<br>Task 02: $M_{2,1,1} = A_{1,2}B_{2,1}$ | Task 09: $P_{1,1} = M_{1,1,1} + M_{2,1,1}$ | Task 13: $S_{1,1} = P_{1,1} + C_{1,1}$ | Task 17: $D_{1,1} = S_{1,1}$ | **None** (Fully local) |
| **$P_1$** | Task 03: $M_{1,1,2} = A_{1,1}B_{1,2}$<br>Task 04: $M_{2,1,2} = A_{1,2}B_{2,2}$ | Task 10: $P_{1,2} = M_{1,1,2} + M_{2,1,2}$ | Task 14: $S_{1,2} = P_{1,2} + C_{1,2}$ | Task 19: $D_{2,1} = S_{1,2}$ *(retained)*<br>Sends $S_{1,2}$ to $P_2$ / Receives $S_{2,1}$ | Sends $S_{1,2}$ to $P_2$,<br>Receives $S_{2,1}$ from $P_2$ |
| **$P_2$** | Task 05: $M_{1,2,1} = A_{2,1}B_{1,1}$<br>Task 06: $M_{2,2,1} = A_{2,2}B_{2,1}$ | Task 11: $P_{2,1} = M_{1,2,1} + M_{2,2,1}$ | Task 15: $S_{2,1} = P_{2,1} + C_{2,1}$ | Task 18: $D_{1,2} = S_{2,1}$ *(retained)*<br>Sends $S_{2,1}$ to $P_1$ / Receives $S_{1,2}$ | Sends $S_{2,1}$ to $P_1$,<br>Receives $S_{1,2}$ from $P_1$ |
| **$P_3$** | Task 07: $M_{1,2,2} = A_{2,1}B_{1,2}$<br>Task 08: $M_{2,2,2} = A_{2,2}B_{2,2}$ | Task 12: $P_{2,2} = M_{1,2,2} + M_{2,2,2}$ | Task 16: $S_{2,2} = P_{2,2} + C_{2,2}$ | Task 20: $D_{2,2} = S_{2,2}$ | **None** (Fully local) |

##### Benefits of this Mapping:
1. **Load Balancing:** Each of the 4 processes executes precisely 2 block multiplications, 1 intermediate addition, 1 matrix addition, and 1 output block handling. Work is perfectly balanced.
2. **Minimal Communication:** Diagonal blocks $D_{1,1}$ and $D_{2,2}$ require zero communication. The only data exchange across the network is a single peer-to-peer swap of blocks $S_{1,2}$ and $S_{2,1}$ between $P_1$ and $P_2$ during transposition.
"""

# ==============================================================================
# algo-2016-q2c
# ==============================================================================
solutions["algo-2016-q2c"] = r"""### Solution

#### 1. Definition of Parallel Algorithms

##### A. Formal Definition (Lecture 11, Slide 4 & 48)
A **parallel algorithm** (or concurrent algorithm), in contrast to a conventional sequential algorithm, is an algorithm designed to execute concurrently across multiple processing elements (such as CPU cores, execution units, or networked computers). The overall computational workload is partitioned into discrete subproblems or tasks that run simultaneously on different devices; their partial solutions are then coordinated, communicated, and combined at the end to produce the correct overall result.

##### B. Essential Attributes of Parallel Algorithms (Lecture 11, Slides 18–19)
- **Concurrency:** The capability to carry out numerous independent operations simultaneously across multiple processing units.
- **Scalability:** The ability of the algorithm to demonstrate improved performance as the number of available processors increases.
- **Locality:** A high ratio of local memory accesses relative to remote memory accesses (minimizing inter-processor communication overhead).
- **Modularity:** Systematic decomposition of complex tasks into well-defined, independently manageable modules.

---

#### 2. Speedup of Parallel Algorithms

##### A. Definition
**Speedup**, denoted by $S_p$ (or $S(p)$), quantifies the performance gain achieved by executing a parallel algorithm on $p$ processors compared to running the problem sequentially on a single processor:
$$S_p = \frac{T_1}{T_p}$$
where:
- $T_1$ is the execution time of the computation on a single processor (strictly defined in theoretical analysis as the execution time of the **fastest known sequential algorithm** for the problem).
- $T_p$ is the execution time of the parallel algorithm on $p$ identical processors.

##### B. Classifications of Speedup
1. **Ideal / Linear Speedup ($S_p = p$):**
   - The execution time decreases in direct linear proportion to the number of processors ($T_p = T_1 / p$).
   - For example, using 8 processors completes the work in exactly 1/8th of the single-processor time. This represents the theoretical benchmark.
2. **Sub-linear Speedup ($S_p < p$):**
   - The standard real-world scenario. Speedup is less than $p$ due to non-zero parallelization overhead:
     - Inter-processor communication delays.
     - Synchronization barriers and lock contention.
     - Processor idle time caused by load imbalance.
     - Inherently sequential portions of the algorithm.
3. **Super-linear Speedup ($S_p > p$):**
   - An apparent speedup greater than $p$ (e.g., achieving a speedup of 10 on 8 processors).
   - In theoretical computation under the Random Access Machine (RAM) model, super-linear speedup is impossible because a single processor could simulate the $p$ processors sequentially in $p \cdot T_p$ time.
   - In practice, it occasionally arises due to:
     - **Cache effects:** The aggregated cache memory of $p$ processors allows the entire dataset to reside in fast L1/L2/L3 cache, eliminating slow main RAM accesses that slowed down the single processor.
     - **Search tree pruning:** In randomized or branch-and-bound search algorithms, one processor may stumble upon an optimal pruning threshold early, truncating large subtrees that a sequential depth-first search would have traversed.

---

#### 3. Efficiency of Parallel Algorithms

##### A. Definition
**Efficiency**, denoted by $E_p$ (or $E(p)$), measures the fraction of time that the processors are actively engaged in performing useful computational work:
$$E_p = \frac{S_p}{p} = \frac{T_1}{p \cdot T_p}$$

##### B. Interpretation and Range
- **Range:** Under ideal conditions, $0 \le E_p \le 1$ (or expressed as a percentage, $0\% \le E_p \le 100\%$).
- If $S_p = p$ (ideal linear speedup), then $E_p = p / p = 1$ ($100\%$ efficiency), meaning all $p$ processors are fully utilized at all times.
- If $E_p = 0.50$, it indicates that on average, each processor is idle or spending half its time on parallelization overhead (communication and synchronization).

##### C. Cost-Optimality
- The **Cost** of a parallel algorithm is defined as the processor-time product:
  $$C_p = p \cdot T_p$$
- A parallel algorithm is **cost-optimal** (or work-optimal) if its total cost is asymptotically proportional to the execution time of the fastest sequential algorithm:
  $$C_p = \Theta(T_1) \iff E_p = \Theta(1)$$
- If an algorithm is cost-optimal, its efficiency remains bounded away from zero by a constant as problem size and processor count scale.

---

#### 4. Theoretical Upper Bound on Speedup: Amdahl's Law

**Amdahl's Law** establishes the fundamental mathematical limit on the maximum speedup achievable by any parallel algorithm when run on $p$ processors.

##### Mathematical Derivation:
1. Let the total workload of an algorithm on 1 processor take time $T_1$.
2. Suppose a fraction $f$ ($0 \le f \le 1$) of the execution time can be parallelized, while the remaining fraction $(1 - f)$ is **strictly sequential** (cannot be parallelized).
3. When executed on $p$ processors:
   - The sequential fraction $(1 - f)$ must still be executed serially, taking $(1 - f) T_1$ time.
   - The parallelizable fraction $f$ is distributed across $p$ processors, taking $\frac{f}{p} T_1$ time.
   - The parallel execution time $T_p$ is bounded by:
     $$T_p = (1 - f) T_1 + \frac{f}{p} T_1 = T_1 \left( (1 - f) + \frac{f}{p} \right)$$
4. Substituting $T_p$ into the definition of Speedup:
   $$S_p = \frac{T_1}{T_p} = \frac{T_1}{T_1 \left( (1 - f) + \frac{f}{p} \right)}$$
   $$\mathbf{S_p = \frac{1}{(1 - f) + \frac{f}{p}}}$$

##### Asymptotic Limit (Infinite Processors):
Taking the mathematical limit as the number of processors approaches infinity ($p \to \infty$):
$$S_\infty = \lim_{p \to \infty} S_p = \lim_{p \to \infty} \frac{1}{(1 - f) + \frac{f}{p}} = \mathbf{\frac{1}{1 - f}}$$

##### Concrete Numerical Illustration:
- Suppose an algorithm is $90\%$ parallelizable ($f = 0.90$), so $10\%$ is inherently sequential ($1 - f = 0.10$).
- With $p = 4$ processors:
  $$S_4 = \frac{1}{0.10 + \frac{0.90}{4}} = \frac{1}{0.10 + 0.225} = \frac{1}{0.325} \approx 3.08$$
- With $p = 100$ processors:
  $$S_{100} = \frac{1}{0.10 + \frac{0.90}{100}} = \frac{1}{0.10 + 0.009} = \frac{1}{0.109} \approx 9.17$$
- With an infinite number of processors ($p \to \infty$):
  $$S_\infty = \frac{1}{1 - 0.90} = \frac{1}{0.10} = 10$$
**Critical Takeaway:** Even with an infinite number of processors, the maximum achievable speedup can never exceed 10! The serial fraction $(1 - f)$ acts as a hard mathematical barrier to parallel performance.

---

#### 5. Summary Table: Speedup and Efficiency Metrics

| Metric | Mathematical Formula | Ideal Value | Practical Reality | Primary Limiting Factors |
| :--- | :---: | :---: | :---: | :--- |
| **Speedup ($S_p$)** | $S_p = \frac{T_1}{T_p}$ | $S_p = p$ (Linear) | $S_p < p$ (Sub-linear) | Amdahl's serial fraction, communication overhead, barrier sync |
| **Efficiency ($E_p$)** | $E_p = \frac{S_p}{p} = \frac{T_1}{p \cdot T_p}$ | $E_p = 1$ ($100\%$) | $E_p < 1$ (Decreases as $p$ grows) | Idle processors, load imbalance, redundant work |
| **Amdahl's Bound** | $S_\infty = \frac{1}{1 - f}$ | $\infty$ (if $f = 1$) | Upper bound $\le \frac{1}{1 - f}$ | Inherently sequential algorithmic components ($1 - f$) |
"""

# ==============================================================================
# algo-2015-q7d (Identical question to algo-2016-q2c)
# ==============================================================================
solutions["algo-2015-q7d"] = r"""### Solution

#### 1. Definition of Parallel Algorithms

##### A. Formal Definition (Lecture 11, Slide 4 & 48)
A **parallel algorithm** (or concurrent algorithm), in contrast to a conventional sequential (or serial) algorithm, is an algorithm designed to execute concurrently across multiple processing devices (such as CPU cores, multiprocessors, or networked cluster nodes). The overall computational problem is decomposed into smaller constituent tasks that run simultaneously on different devices; their partial results are subsequently communicated, synchronized, and combined at the end to produce the correct overall solution.

##### B. Key Characteristics of Parallel Algorithms (Lecture 11, Slides 18–19)
- **Concurrency:** The ability to execute multiple independent computational steps at the exact same physical instant.
- **Scalability:** The ability of the algorithm to effectively leverage larger numbers of processors to solve larger problems faster.
- **Locality:** Ensuring that processors primarily access local memory rather than remote memory, minimizing expensive network or bus communication.
- **Modularity:** Decomposing complex systems into simpler, decoupled computational stages.

---

#### 2. Speedup of Parallel Algorithms

##### A. Definition
**Speedup**, denoted by $S_p$ (or $S(p)$), measures the relative performance advantage gained by executing an algorithm on $p$ parallel processors compared to running the same problem on a single processor:
$$S_p = \frac{T_1}{T_p}$$
where:
- $T_1$ is the sequential execution time on 1 processor (theoretically taken as the execution time of the **fastest known sequential algorithm** for the problem).
- $T_p$ is the execution time of the parallel algorithm using $p$ identical processors.

##### B. Regimes of Speedup
1. **Ideal / Linear Speedup ($S_p = p$):**
   - The algorithm runs $p$ times faster on $p$ processors ($T_p = T_1 / p$).
   - This represents the theoretical benchmark for parallel efficiency.
2. **Sub-linear Speedup ($S_p < p$):**
   - The typical behavior in practical computing. Speedup is dampened due to parallel overheads:
     - Inter-process communication delays.
     - Synchronization barriers and lock contention.
     - Processor idle time due to imperfect load balancing.
     - The presence of inherently serial code segments.
3. **Super-linear Speedup ($S_p > p$):**
   - An apparent speedup exceeding the processor count ($S_p > p$).
   - While theoretically impossible under standard deterministic RAM models (since one processor could simulate $p$ processors in $p \cdot T_p$ time), it occasionally occurs in practice due to:
     - **Aggregated Cache Memory:** Multiple processors pool together larger total cache memory, enabling huge problem instances to fit entirely in high-speed L1/L2/L3 cache and avoiding slow main memory latency.
     - **Non-deterministic Search Pruning:** In randomized or heuristic tree search algorithms, parallel threads may hit a target or pruning threshold much earlier than sequential depth-first search.

---

#### 3. Efficiency of Parallel Algorithms

##### A. Definition
**Efficiency**, denoted by $E_p$ (or $E(p)$), characterizes the average fraction of time that the allocated processors are performing useful computational work:
$$E_p = \frac{S_p}{p} = \frac{T_1}{p \cdot T_p}$$

##### B. Properties and Significance
- **Theoretical Range:** Under normal conditions, $0 \le E_p \le 1$ (or $0\% \le E_p \le 100\%$).
- When $S_p = p$ (linear speedup), $E_p = 1$ ($100\%$ efficiency), meaning no processor cycles are wasted.
- As the processor count $p$ increases for a fixed problem size $n$, efficiency typically **declines** because communication and synchronization overheads grow while each processor gets a smaller share of useful work.

##### C. Cost-Optimality
- The **Cost** (or processor-time product) is defined as:
  $$C_p = p \cdot T_p$$
- A parallel algorithm is **cost-optimal** (or work-optimal) if its total cost is asymptotically of the same order as the running time of the fastest sequential algorithm:
  $$C_p = \Theta(T_1) \iff E_p = \Theta(1)$$
- Cost-optimality ensures that the hardware resources are utilized with constant efficiency as the problem scales.

---

#### 4. Theoretical Upper Bound on Speedup: Amdahl's Law

**Amdahl's Law** establishes the fundamental mathematical limit on the maximum achievable speedup for a problem of fixed size when parallelized across $p$ processors.

##### Mathematical Derivation:
1. Let $T_1$ be the execution time of an algorithm on a single processor.
2. Suppose that a fraction $f$ ($0 \le f \le 1$) of the execution time can be parallelized, while the remaining fraction $(1 - f)$ is **strictly sequential** (must be performed serially).
3. On $p$ processors:
   - The serial part requires $(1 - f) T_1$ time.
   - The parallel part is divided among $p$ processors, requiring $\frac{f}{p} T_1$ time.
   - Total parallel execution time is:
     $$T_p = (1 - f) T_1 + \frac{f}{p} T_1 = T_1 \left( (1 - f) + \frac{f}{p} \right)$$
4. From the definition of Speedup:
   $$S_p = \frac{T_1}{T_p} = \frac{T_1}{T_1 \left( (1 - f) + \frac{f}{p} \right)} = \mathbf{\frac{1}{(1 - f) + \frac{f}{p}}}$$

##### Asymptotic Limit ($p \to \infty$):
As the number of processors increases without bound:
$$S_\infty = \lim_{p \to \infty} S_p = \lim_{p \to \infty} \frac{1}{(1 - f) + \frac{f}{p}} = \mathbf{\frac{1}{1 - f}}$$

##### Numerical Example:
- If an algorithm is $95\%$ parallelizable ($f = 0.95$), then $5\%$ is strictly serial ($1 - f = 0.05$).
- On $p = 10$ processors:
  $$S_{10} = \frac{1}{0.05 + \frac{0.95}{10}} = \frac{1}{0.05 + 0.095} = \frac{1}{0.145} \approx 6.90$$
- On $p = 100$ processors:
  $$S_{100} = \frac{1}{0.05 + \frac{0.95}{100}} = \frac{1}{0.05 + 0.0095} = \frac{1}{0.0595} \approx 16.81$$
- On an infinite number of processors ($p \to \infty$):
  $$S_\infty = \frac{1}{1 - 0.95} = \frac{1}{0.05} = 20$$
**Conclusion:** Even with unlimited processors, speedup is strictly capped at 20. The non-parallelizable portion $(1 - f)$ dictates the performance ceiling.

---

#### 5. Summary Table: Speedup and Efficiency Metrics

| Metric | Mathematical Formula | Ideal Value | Practical Behavior | Limiting Factors |
| :--- | :---: | :---: | :---: | :--- |
| **Speedup ($S_p$)** | $S_p = \frac{T_1}{T_p}$ | $S_p = p$ | $S_p < p$ | Sequential bottleneck ($1 - f$), communication latency, sync barriers |
| **Efficiency ($E_p$)** | $E_p = \frac{S_p}{p} = \frac{T_1}{p \cdot T_p}$ | $E_p = 1$ ($100\%$) | $E_p < 1$ | Idle processor cycles, communication overhead, load imbalance |
| **Amdahl's Limit** | $S_\infty = \frac{1}{1 - f}$ | $\infty$ (if $f = 1$) | Max speedup $\le \frac{1}{1 - f}$ | Inherently serial operations (I/O, synchronization, initialization) |
"""

output_data = {
    "topic_id": 11,
    "keyword": "#ParallelAlgorithms",
    "solutions": solutions
}

with open(OUT_FILE, "w", encoding="utf-8") as f:
    json.dump(output_data, f, indent=2, ensure_ascii=False)

print(f"Successfully generated {OUT_FILE} with {len(solutions)} solutions.")
