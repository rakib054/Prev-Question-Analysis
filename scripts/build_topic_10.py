import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "data" / "solutions" / "algo" / "topic_10.json"

solutions = {}

# ---------------------------------------------------------------------------
# algo-2023-q2a
# ---------------------------------------------------------------------------
solutions["algo-2023-q2a"] = """### Solution

#### 1. Meaning of Algorithm Correctness
An algorithm is defined as **correct** if, for every valid input instance that satisfies its specified **pre-conditions**, the algorithm terminates after a finite number of steps and produces an output that satisfies its specified **post-conditions**.

Formally, algorithm correctness is divided into two fundamental components:
1. **Partial Correctness:** If the algorithm terminates on a valid input, the output produced is guaranteed to be correct according to the specification.
2. **Termination:** The algorithm is guaranteed to halt in a finite number of operational steps on every valid input instance.

$$\\text{Total Correctness} = \\text{Partial Correctness} + \\text{Termination}$$

##### Why Mathematical Proofs Are Necessary (Lecture 10, Slide 9):
- **Limitations of Empirical / Unit Testing:**
  - Testing executes an algorithm on a finite sample of input instances. However, for most algorithms, the input domain is either infinite or astronomically large (e.g., sorting all permutations of size $n$, arbitrary real numbers, general graphs).
  - Testing cannot exhaustively cover all cases. As Edsger W. Dijkstra famously stated:
    > *\"Program testing can be used to show the presence of bugs, but never to show their absence!\"*
  - Unit testing cannot verify termination conditions or mathematically prove the absence of infinite loops.
- **Role of Formal Proofs:**
  A mathematical proof establishes that the algorithm behaves correctly for **all** inputs in the problem domain simultaneously by reasoning about its abstract logic and structural properties.

---

#### 2. Main Types of Mathematical Proofs for Algorithm Correctness
In computer science theory and curriculum (Lecture 10), the primary mathematical proof techniques include:
1. **Proof by Loop Invariant** (for iterative algorithms containing loops)
2. **Proof by Mathematical Induction** (for recursive and divide-and-conquer algorithms)
3. **Proof by Contradiction ($Reductio\\ ad\\ Absurdum$)**
4. **Direct Deductive Proof / Hoare Logic** (for straight-line, sequential algorithmic blocks)
5. **Exchange Arguments** (specifically for greedy optimization algorithms)

---

#### 3. In-Depth Explanation of Each Proof Type with Examples

##### Type 1: Proof by Loop Invariant (Iterative Algorithms)
A **loop invariant** is a formal logical assertion about program variables that is true before, during, and after each iteration of a loop.

To establish correctness using a loop invariant, one must prove three mandatory properties (directly analogous to mathematical induction):
1. **Initialization:** The invariant is true prior to the first iteration of the loop (Base Case).
2. **Maintenance:** If the invariant is true before an iteration of the loop, it remains true before the next iteration (Inductive Step).
3. **Termination:** When the loop terminates, the invariant provides a useful property that, combined with the reason the loop terminated, shows that the algorithm is correct (Conclusion / Post-condition).

###### Concrete Example: Correctness of Exponentiation ($x^n$) [Lecture 10, Slides 16–20]
Consider the iterative algorithm to compute $x^n$ for base $x \\in \\mathbb{R}$ and integer exponent $n \\ge 0$:

```text
Algorithm Power(x, n):
Input: Real number x, integer n >= 0
Output: ans = x^n

1. ans = 1
2. i = 0
3. while i < n do:
4.     ans = ans * x
5.     i = i + 1
6. return ans
```

- **Loop Invariant ($\\mathcal{I}$):**
  At the start of each iteration of the `while` loop (before Line 4 executes):
  $$\\text{ans} = x^i \\quad \\text{and} \\quad 0 \\le i \\le n$$

- **Proof of Correctness:**
  - **1. Initialization:**
    Prior to the first iteration of the loop, Line 1 sets $\\text{ans} = 1$ and Line 2 sets $i = 0$.
    Since $x^0 = 1$ (by definition of exponentiation for any $x \\neq 0$ and conventionally $0^0 = 1$ in algorithmic contexts):
    $$\\text{ans} = 1 = x^0 = x^i$$
    Furthermore, because $n \\ge 0$, the inequality $0 \\le i \\le n$ holds ($0 \\le 0 \\le n$). Thus, the invariant is true before the first iteration.
  - **2. Maintenance:**
    Assume the invariant $\\mathcal{I}$ holds at the start of an arbitrary iteration where the loop condition $i < n$ is true. That is:
    $$\\text{ans} = x^k \\quad \\text{with } 0 \\le k < n$$
    During this iteration:
    - Line 4 updates `ans`:
      $$\\text{ans}' = \\text{ans} \\cdot x = x^k \\cdot x = x^{k+1}$$
    - Line 5 increments $i$:
      $$i' = k + 1$$
    Substituting $i'$ into $\\text{ans}'$:
    $$\\text{ans}' = x^{i'}$$
    Since $k < n$ and $k$ is an integer, $k + 1 \\le n$, which implies $0 \\le i' \\le n$.
    Therefore, the invariant remains true before the next iteration.
  - **3. Termination:**
    The loop terminates when the loop guard $i < n$ evaluates to false, which means $i \\ge n$.
    Because $i$ starts at $0$ and increases by strictly $1$ per iteration, the loop terminates precisely when $i = n$.
    Applying the loop invariant at termination with $i = n$:
    $$\\text{ans} = x^i = x^n$$
    Hence, upon loop termination, the returned value `ans` equals $x^n$, which matches the post-condition. This proves the algorithm is completely correct.

---

##### Type 2: Proof by Mathematical Induction (Recursive Algorithms)
Mathematical induction directly models the self-referential structure of recursive algorithms:
1. **Base Case:** Prove that the algorithm correctly computes the output for the smallest problem instance (e.g., $n = 0$ or $n = 1$).
2. **Inductive Hypothesis:** Assume that the algorithm correctly computes the output for all problem instances of size $k < n$ (or $k = n - 1$).
3. **Inductive Step:** Using the hypothesis, prove that the algorithm produces the correct output for an input instance of size $n$.

###### Concrete Example: Correctness of Recursive Power Function
```text
Algorithm RecursivePower(x, n):
Input: Real number x, integer n >= 0
Output: x^n

1. if n == 0 then
2.     return 1
3. else
4.     return x * RecursivePower(x, n - 1)
```

- **Proof by Weak Mathematical Induction on $n$:**
  - **Base Case ($n = 0$):**
    For $n = 0$, the condition in Line 1 is true. Line 2 executes and returns $1$. Since $x^0 = 1$ for any real number $x$, the algorithm produces the correct output.
  - **Inductive Hypothesis:**
    Assume that for some arbitrary integer $k \\ge 0$, `RecursivePower(x, k)` correctly terminates and returns $x^k$.
  - **Inductive Step:**
    Consider the algorithm executing with exponent $n = k + 1$.
    Since $k \\ge 0$, we have $n = k + 1 \\ge 1 > 0$.
    Line 1 evaluates to false, and control passes to Line 4:
    $$\\text{result} = x \\cdot \\text{RecursivePower}(x, k)$$
    By the Inductive Hypothesis, the recursive call `RecursivePower(x, k)` terminates and returns $x^k$.
    Therefore:
    $$\\text{result} = x \\cdot x^k = x^{k+1} = x^n$$
    Thus, the algorithm correctly returns $x^n$ for input size $n = k + 1$.
  - **Conclusion:** By the principle of mathematical induction, `RecursivePower(x, n)` is correct for all non-negative integers $n \\ge 0$.

---

##### Type 3: Proof by Contradiction ($Reductio\\ ad\\ Absurdum$)
In a proof by contradiction, we establish that a proposition $P$ is true by showing that assuming its logical negation $(\\neg P)$ inevitably leads to a contradiction (an impossible mathematical condition or violation of known premises).

- **Standard Procedure:**
  1. State the theorem $P$: The algorithm always terminates with the correct output for any valid input.
  2. Assume $\\neg P$: There exists a valid input instance for which the algorithm fails (either produces an incorrect result or fails to find an existing solution).
  3. Deduce consequences from $\\neg P$ using sound algorithmic transitions.
  4. Derive a logical contradiction (e.g., $A < A$, or an empty set containing an element).
  5. Conclude that $\\neg P$ is false, hence $P$ is true.

###### Concrete Example: Correctness of Binary Search [Lecture 10, Slide 13]
- **Proposition:** Given an array $A[0 \\dots n-1]$ sorted in non-decreasing order and a target value $x$. If $x \\in A$, Binary Search will find an index $m$ such that $A[m] = x$.
- **Proof by Contradiction:**
  1. **Assume $\\neg P$:** Target $x$ exists in the array at index $k$ ($A[k] = x$), but Binary Search **fails to find it** and terminates returning $-1$.
  2. In each iteration, Binary Search inspects $\\text{mid} = \\lfloor(\\text{low} + \\text{high})/2\\rfloor$:
     - If $x < A[\\text{mid}]$, because $A$ is sorted, $A[j] \\ge A[\\text{mid}] > x$ for all $j \\ge \\text{mid}$. Thus $k < \\text{mid} \\implies k \\le \\text{mid}-1$. The algorithm sets $\\text{high} = \\text{mid}-1$.
     - If $x > A[\\text{mid}]$, symmetrically, $A[j] \\le A[\\text{mid}] < x$ for all $j \\le \\text{mid}$. Thus $k > \\text{mid} \\implies k \\ge \\text{mid}+1$. The algorithm sets $\\text{low} = \\text{mid}+1$.
  3. Thus, at every iteration, no valid occurrence of $x$ is ever discarded. If $x \\in A$, then $k$ remains strictly within $[\\text{low}, \\text{high}]$.
  4. Because the search interval strictly halves at each step, it must eventually shrink to a single element where $\\text{low} = \\text{high} = k$. At that point, $\\text{mid} = k$, so $A[\\text{mid}] = A[k] = x$, and the algorithm returns $k$.
  5. In order for the algorithm to fail and return $-1$, the loop must terminate with $\\text{low} > \\text{high}$ (an empty interval).
  6. But if $k \\in [\\text{low}, \\text{high}]$ at all steps, an empty interval implies $\\text{low} \\le k \\le \\text{high} < \\text{low} \\implies \\text{low} < \\text{low}$, which is a contradiction.
  7. Therefore, the assumption $\\neg P$ is false, proving Binary Search is correct.

---

##### Type 4: Direct Deductive Proof / Hoare Logic (Sequential Blocks)
A **direct proof** establishes correctness by directly applying algebraic rules, axioms, and logical inferences from pre-conditions to post-conditions without loops or recursion. This is formalized using **Hoare Triples**:
$$\\{P\\} \\, C \\, \\{Q\\}$$
where execution of code $C$ starting in any state satisfying pre-condition $P$ terminates in a state satisfying post-condition $Q$.

###### Concrete Example: In-Place Variable Swap Without Temporary Storage
```text
Algorithm Swap(x, y):
Input: Variables x = a, y = b
Output: x = b, y = a

1. x = x + y
2. y = x - y
3. x = x - y
```
- **Pre-condition ($P$):** $\\{x = a \\land y = b\\}$
- **Step-by-Step Deductive Trace:**
  - After Line 1: $x_1 = a + b$ and $y_1 = b$.
  - After Line 2: $y_2 = x_1 - y_1 = (a + b) - b = a$.
  - After Line 3: $x_3 = x_1 - y_2 = (a + b) - a = b$.
- **Post-condition ($Q$):** $\\{x_3 = b \\land y_2 = a\\}$.
Every step follows strictly from the axioms of arithmetic, providing a direct mathematical proof of correctness.

---

##### Type 5: Exchange Arguments (Greedy Algorithms)
Used specifically for greedy algorithms, the **exchange argument** proves that the sequence of greedy choices leads to a globally optimal solution:
1. Consider an arbitrary optimal solution $O$ that differs from the greedy solution $G$.
2. Identify the first choice where $O$ diverges from $G$.
3. "Exchange" the choice in $O$ with the greedy choice, and prove that this exchange does not decrease the solution's objective quality.
4. Repeatedly apply the exchange until $O$ is transformed into $G$ without loss of optimality, proving $G$ is itself optimal.

---

#### 4. Summary Comparison of Correctness Proof Techniques

| Proof Method | Applicable Algorithm Type | Core Verification Mechanism | Canonical Examples |
| :--- | :--- | :--- | :--- |
| **Loop Invariant** | Iterative algorithms (`for`, `while`) | 1. Initialization<br>2. Maintenance<br>3. Termination | Selection Sort, Insertion Sort, Power loop, Find-Min |
| **Mathematical Induction** | Recursive & Divide-and-Conquer | 1. Base Case<br>2. Inductive Hypothesis<br>3. Inductive Step | Merge Sort, Quick Sort, Recursive Power, Tree Traversals |
| **Proof by Contradiction** | Search, Graph cuts, Optimization | Assume failure ($\\neg P$) $\\implies$ derive impossible state | Binary Search, Prim's / Kruskal's MST, Dijkstra's algorithm |
| **Direct Proof / Hoare Logic** | Straight-line sequential blocks | Axiomatic state substitution $\\{P\\} C \\{Q\\}$ | Variable swaps, arithmetic transforms, formula evaluations |
| **Exchange Argument** | Greedy optimization algorithms | Transform arbitrary optimal $O$ into greedy $G$ safely | Activity Selection, Huffman Coding, Fractional Knapsack |
"""

# ---------------------------------------------------------------------------
# algo-2023-q2c
# ---------------------------------------------------------------------------
solutions["algo-2023-q2c"] = """### Solution

#### Part 1: How to Identify Errors in the Implementation of Any Algorithm

In software engineering and theoretical computer science, identifying implementation errors (bugs) requires a multi-layered approach combining defensive design, empirical testing, formal code inspection, and dynamic validation (as outlined in **Lecture 10, Slide 8**):

##### 1. Prevention and Clean Algorithmic Design (Defensive Programming)
- *"Don't make the errors in the first place (seriously)"*: The most effective way to eliminate implementation errors is to write simple, clear, and unambiguous code.
- **Modular Decomposition:** Break down complex algorithmic procedures into small, single-purpose functions or subroutines. Each module should perform one dedicated task with well-defined inputs and outputs.
- **Minimizing Global State:** Ensure functions are referentially transparent and side-effect free, reducing hidden state dependencies.

##### 2. Comprehensive Unit Testing & Boundary Case Analysis
- **Targeted Unit Tests:** Test individual components, subroutines, and helper functions in isolation rather than testing only the monolithic system as a whole.
- **Systematic Boundary and Edge Case Testing:** The vast majority of algorithmic bugs occur at boundary conditions:
  - Empty inputs ($n = 0$, `null` pointers, empty lists).
  - Minimal size inputs ($n = 1$, single-node graphs, two-element arrays).
  - Boundary values (first and last elements, identical elements / all-duplicate arrays).
  - Numerical limits (integer overflow, negative weights, division by near-zero).
- **Differential / Fuzz Testing:** Compare the output of the optimized implementation against a simple, brute-force reference implementation using thousands of randomly generated inputs.
- *Theoretical Limitation (Lecture 10, Slide 9):* Unit testing can demonstrate the presence of errors, but because the input domain is infinite, testing alone can never mathematically guarantee that an implementation is completely error-free.

##### 3. Structured Code Review & Peer Walkthroughs
- **Peer Code Reviews:** Sit down with a fellow engineer and explain the implementation line-by-line.
- **Verbal Walkthrough:** Explaining the underlying logic out loud forces the developer to articulate implicit assumptions, immediately exposing off-by-one errors (`<` versus `<=`), uninitialized variables, and faulty loop bounds.

##### 4. Formal Runtime Assertions & Invariant Verification
- Embed runtime assertions (`assert`) directly inside loops and function headers:
  - **Pre-condition Checks:** Verify that input parameters satisfy expected invariants upon function entry (e.g., `assert(is_sorted(arr))`).
  - **Loop Invariants:** Place assertions at the beginning of each iteration to confirm that intermediate state properties hold continuously.
  - **Post-condition Checks:** Assert that output values satisfy the mathematical specification before returning.
- If an assertion fails during execution, the exact line and state where the algorithmic contract was violated is immediately identified.

##### 5. Tracing, State Tables, and Debugging Tools
- **Desk-Checking (Trace Tables):** Manually construct a trace table tracking all variable values across iterations for a small, non-trivial sample input.
- **Interactive Debuggers & Memory Analyzers:** Use step-through debuggers to observe control-flow branches, and tools like Valgrind or AddressSanitizer to detect buffer overflows, dangling pointers, and memory leaks.

---

#### Part 2: Proving the Correctness of Binary Search Using Proof by Contradiction

##### 1. Algorithm Specification & Pseudocode
Binary Search searches for a target value $x$ within an array $A[0 \\dots n-1]$ sorted in non-decreasing order.

```text
Algorithm BinarySearch(A, n, x):
Input: Sorted array A[0 ... n-1] such that A[0] <= A[1] <= ... <= A[n-1], target value x
Output: Index m such that A[m] == x, or -1 if x does not exist in A

1. low = 0
2. high = n - 1
3. while low <= high do:
4.     mid = floor((low + high) / 2)
5.     if A[mid] == x then
6.         return mid
7.     else if x < A[mid] then
8.         high = mid - 1
9.     else
10.        low = mid + 1
11. return -1
```

- **Formal Pre-condition ($P$):**
  $$P: \\forall i \\in \\{0, 1, \\dots, n-2\\}, \\quad A[i] \\le A[i+1], \\quad \\text{and } n \\ge 0$$
- **Formal Post-condition ($Q$):**
  $$Q: \\begin{cases} \\text{Returns } m \\in \\{0, \\dots, n-1\\} \\text{ such that } A[m] = x & \\text{if } x \\in A \\\\ \\text{Returns } -1 & \\text{if } x \\notin A \\end{cases}$$

---

##### 2. Step-by-Step Proof by Contradiction (Lecture 10, Slide 13)

###### Step 1: Formulate the Contradiction Hypothesis
To prove that Binary Search is correct, we assume the negation of its correctness claim:
> **Assumption for Contradiction:**  
> Suppose the target $x$ is present in the array $A$ (i.e., there exists at least one index $k \\in \\{0, 1, \\dots, n-1\\}$ such that $A[k] = x$), but the algorithm **fails to find it** and terminates at Line 11 returning $-1$.

---

###### Step 2: Establish the Search Space Invariant
We establish the following property about the active search interval $[\\text{low}, \\text{high}]$:
> **Search Window Invariant:** At the start of every iteration of the `while` loop, if $x \\in A$, then $x$ must be contained within the current sub-array $A[\\text{low} \\dots \\text{high}]$. That is:
> $$\\text{low} \\le k \\le \\text{high}$$

- **Prior to the First Iteration:**
  $\\text{low} = 0$ and $\\text{high} = n - 1$.
  Since $k$ is a valid index in the array of size $n$, $0 \\le k \\le n - 1$.
  Thus, $\\text{low} \\le k \\le \\text{high}$ holds initially.

---

###### Step 3: Verify Search Space Elimination at Each Step
In any iteration where $\\text{low} \\le \\text{high}$, the algorithm selects the midpoint $\\text{mid} = \\lfloor (\\text{low} + \\text{high}) / 2 \\rfloor$.
Because $\\text{low} \\le \\text{high}$, we have $\\text{low} \\le \\text{mid} \\le \\text{high}$.

Now, consider the three mutually exclusive comparison branches:
1. **Case 1: $A[\\text{mid}] == x$**
   - The condition at Line 5 is met, and the algorithm executes Line 6, returning $\\text{mid}$.
   - The algorithm successfully finds the target!
   - This directly contradicts our hypothesis that the algorithm failed to find $x$.

2. **Case 2: $x < A[\\text{mid}]$**
   - Because array $A$ is sorted in non-decreasing order:
     $$\\forall j \\in \\{\\text{mid}, \\text{mid}+1, \\dots, \\text{high}\\}, \\quad A[j] \\ge A[\\text{mid}] > x$$
   - This proves that $x$ cannot reside at index $\\text{mid}$ or any index to its right.
   - Therefore, if $A[k] = x$, the true index $k$ must strictly satisfy:
     $$k < \\text{mid} \\implies k \\le \\text{mid} - 1$$
   - The algorithm updates $\\text{high}_{\\text{new}} = \\text{mid} - 1$ while $\\text{low}$ remains unchanged.
   - Hence, the property $\\text{low} \\le k \\le \\text{high}_{\\text{new}}$ is strictly preserved.
   - **No valid occurrence of $x$ is ever eliminated from the search window.**

3. **Case 3: $x > A[\\text{mid}]$**
   - Because array $A$ is sorted in non-decreasing order:
     $$\\forall j \\in \\{\\text{low}, \\dots, \\text{mid}\\}, \\quad A[j] \\le A[\\text{mid}] < x$$
   - This proves that $x$ cannot reside at index $\\text{mid}$ or any index to its left.
   - Therefore, if $A[k] = x$, the true index $k$ must strictly satisfy:
     $$k > \\text{mid} \\implies k \\ge \\text{mid} + 1$$
   - The algorithm updates $\\text{low}_{\\text{new}} = \\text{mid} + 1$ while $\\text{high}$ remains unchanged.
   - Hence, the property $\\text{low}_{\\text{new}} \\le k \\le \\text{high}$ is strictly preserved.
   - **No valid occurrence of $x$ is ever eliminated from the search window.**

---

###### Step 4: Termination and Derivation of the Contradiction
- In every iteration where $A[\\text{mid}] \\neq x$, the length of the search interval $L = \\text{high} - \\text{low} + 1$ strictly decreases:
  $$L_{\\text{new}} \\le \\left\\lfloor \\frac{L}{2} \\right\\rfloor$$
  Because $L$ is a sequence of strictly decreasing positive integers, the loop must terminate in at most $\\lfloor \\lg n \\rfloor + 1$ steps.
- As long as the interval is non-empty, the true index $k$ must lie within it ($\\text{low} \\le k \\le \\text{high}$).
- When the interval shrinks to a single element ($L = 1$, where $\\text{low} = \\text{high} = k$), the midpoint must be:
  $$\\text{mid} = \\left\\lfloor \\frac{k + k}{2} \\right\\rfloor = k$$
  At this step, $A[\\text{mid}] = A[k] = x$, so the algorithm enters Case 1 and returns $k$.
- Now, for the algorithm to terminate at Line 11 and return $-1$, the `while` loop condition $(\\text{low} \\le \\text{high})$ must become false. That is, the loop must terminate with:
  $$\\text{low} > \\text{high}$$
- But from Step 3, we proved that $k$ is never eliminated from $[\\text{low}, \\text{high}]$, meaning:
  $$\\text{low} \\le k \\le \\text{high}$$
- Combining $\\text{low} \\le k \\le \\text{high}$ with the termination condition $\\text{low} > \\text{high}$ gives:
  $$\\text{low} \\le k \\le \\text{high} < \\text{low} \\implies \\text{low} < \\text{low}$$
  This is a blatant mathematical contradiction ($c < c$ is impossible for any integer $c$).

---

###### Step 5: Conclusion
The assumption that *"the target is present in the array, but the algorithm fails to find it"* leads to a strict contradiction.
Therefore, the assumption is false, and the algorithm is guaranteed to find $x$ whenever $x \\in A$.

Furthermore, if $x \\notin A$, the algorithm can never execute Line 6 (since $A[\\text{mid}] = x$ is impossible), so it must eventually reach $\\text{low} > \\text{high}$ and correctly return $-1$.
Thus, Binary Search is proven completely correct.
"""

# ---------------------------------------------------------------------------
# algo-2020-q1c
# ---------------------------------------------------------------------------
solutions["algo-2020-q1c"] = """### Solution

#### 1. Definition of Pre-condition
A **pre-condition** is a formal assertion, predicate, or set of mathematical conditions that must evaluate to **true** immediately before the execution of an algorithm, function, or program segment in order to guarantee its proper execution and correct output.

In axiomatic program verification (**Hoare Logic**), an algorithm's execution contract is formalized by the Hoare Triple:
$$\\{P\\} \\, C \\, \\{Q\\}$$
where:
- $P$ is the **Pre-condition** (the required input state before executing $C$).
- $C$ is the **Command / Algorithmic procedure**.
- $Q$ is the **Post-condition** (the guaranteed output state upon termination).

##### Key Characteristics of Pre-conditions:
1. **Contractual Obligation:** The caller (or input provider) is responsible for supplying inputs that satisfy the pre-condition $P$.
2. **Conditional Guarantee:** If and only if $P$ is satisfied, the algorithm guarantees termination and output correctness satisfying $Q$.
3. **Undefined Behavior upon Violation:** If the pre-condition $P$ is violated before execution, the algorithm makes no guarantees—it may crash, loop infinitely, or produce erroneous results.

---

#### 2. Overview of the Bellman-Ford Algorithm
The **Bellman-Ford algorithm** solves the **Single-Source Shortest Paths (SSSP)** problem on a weighted directed graph. It computes the shortest path distance from a single source vertex $s$ to all other vertices in the graph, even when edge weights are negative, and it can detect whether a negative-weight cycle exists that is reachable from the source.

---

#### 3. Pre-conditions of the Bellman-Ford Algorithm
For the Bellman-Ford algorithm to be executed and guarantee mathematically correct shortest path outputs, the following pre-conditions must be satisfied:

1. **Graph Specification Pre-condition:**
   - The input graph $G = (V, E)$ must be a finite directed graph.
   - The vertex set $V$ must be non-empty ($|V| \\ge 1$), and the edge set $E$ is finite ($E \\subseteq V \\times V$).

2. **Edge Weight Function Pre-condition:**
   - A real-valued weight function $w: E \\to \\mathbb{R}$ is defined for every directed edge $(u, v) \\in E$.
   - **Permissibility:** Edge weights may be positive, zero, or negative ($w(u, v) < 0$ is explicitly permitted, unlike Dijkstra's algorithm which strictly requires $w(u, v) \\ge 0$).

3. **Source Vertex Validity Pre-condition:**
   - A distinguished source vertex $s$ must belong to the vertex set:
     $$s \\in V$$

4. **Absence of Reachable Negative-Weight Cycles (Critical Pre-condition for SSSP Distances):**
   - For the algorithm to return finite, well-defined shortest path distances $\\delta(s, v)$ for all reachable vertices $v$, the graph $G$ must contain **no negative-weight cycles that are reachable from the source $s$**.
   - Formally, there exists no directed cycle $C = \\langle v_0, v_1, \\dots, v_k = v_0 \\rangle$ reachable from $s$ such that:
     $$\\sum_{i=1}^k w(v_{i-1}, v_i) < 0$$
   - *Note on Dual Pre-condition Context:* If the intended task of Bellman-Ford is strictly **negative cycle detection**, this pre-condition is relaxed, and the post-condition is a boolean flag (`true` if no negative cycles are reachable, `false` if a negative cycle is reachable).

---

#### 4. Summary Table of Bellman-Ford Specifications

| Component | Formal Specification |
| :--- | :--- |
| **Input** | Directed graph $G = (V, E)$, weight function $w: E \\to \\mathbb{R}$, source vertex $s \\in V$ |
| **Pre-conditions** | 1. $G$ is a finite directed graph with $|V| \\ge 1$.<br>2. Each edge $(u, v) \\in E$ has a real weight $w(u, v) \\in \\mathbb{R}$.<br>3. Source vertex $s \\in V$.<br>4. No negative-weight cycle reachable from $s$ exists in $G$ (for valid shortest path output). |
| **Post-conditions** | Returns `true` and sets $d[v] = \\delta(s, v)$ for all $v \\in V$ if no reachable negative cycle exists; returns `false` if a reachable negative-weight cycle is detected. |
"""

# ---------------------------------------------------------------------------
# algo-2017-q5a
# ---------------------------------------------------------------------------
solutions["algo-2017-q5a"] = """### Solution

#### 1. Definition of Pre-condition
A **pre-condition** is a formal mathematical predicate or assertion about program variables, input parameters, and environment state that must evaluate to **true** immediately prior to the execution of an algorithm or program module.

In axiomatic program semantics (**Hoare Logic**), this relationship is expressed using a Hoare Triple:
$$\\{P\\} \\, C \\, \\{Q\\}$$
where:
- **$P$ (Pre-condition):** The initial requirements and constraints that must be satisfied by the input data before the algorithm begins.
- **$C$ (Code / Algorithm):** The sequence of computational instructions that transforms the state.
- **$Q$ (Post-condition):** The assertion that describes the required output state upon termination.

##### Key Principles of Pre-conditions:
1. **Algorithmic Contract:** The pre-condition defines the legal domain of inputs for which the algorithm is designed. If the input meets $P$, the algorithm guarantees that it will terminate and satisfy post-condition $Q$.
2. **Consequences of Violation:** If an input violates the pre-condition, the algorithm's contract is void: the algorithm may produce incorrect results, terminate prematurely with a runtime error, or enter an infinite loop.
3. **Comparison with Post-condition:** While a pre-condition characterizes the valid input space, a post-condition characterizes the desired output state.

---

#### 2. Pre-conditions of the Bellman-Ford Algorithm
The Bellman-Ford algorithm solves the Single-Source Shortest Paths (SSSP) problem from a designated source vertex $s$ to all vertices in a weighted, directed graph $G = (V, E, w)$.

The formal pre-conditions required by Bellman-Ford are:
1. **Graph Structure Pre-condition:**
   $$G = (V, E) \\text{ is a finite directed graph with } |V| \\ge 1 \\text{ and } |E| \\ge 0$$
2. **Weight Function Pre-condition:**
   Each directed edge $e = (u, v) \\in E$ has an associated real-valued weight:
   $$w: E \\to \\mathbb{R}$$
   *(Note: Negative weights $w(u, v) < 0$ are explicitly allowed).*
3. **Source Vertex Pre-condition:**
   The source vertex $s$ must be a valid vertex in $G$:
   $$s \\in V$$
4. **Absence of Reachable Negative-Weight Cycles (Strict Pre-condition for SSSP):**
   There must be **no directed negative-weight cycle** reachable from the source vertex $s$. Formally, for every directed cycle $C = \\langle v_0, v_1, \\dots, v_k = v_0 \\rangle$ that is reachable from $s$:
   $$w(C) = \\sum_{i=1}^k w(v_{i-1}, v_i) \\ge 0$$

---

#### 3. Detailed Explanation of the Pre-conditions

##### 1. Why are Negative Edge Weights Allowed?
- Unlike **Dijkstra's algorithm**, which relies on the greedy choice property and strictly requires non-negative edge weights ($\\forall e \\in E, w(e) \\ge 0$), Bellman-Ford uses a dynamic programming approach based on **edge relaxation**.
- It systematically updates distance estimates over $|V|-1$ passes. Because relaxation works monotonically regardless of the sign of edge weights, individual negative weights do not cause the algorithm to fail.

##### 2. Why Must There Be No Reachable Negative-Weight Cycles?
- **The Concept of Shortest Path Breaks Down:**
  If a cycle $C$ reachable from source $s$ has a net negative weight ($w(C) < 0$), an agent can traverse the path from $s$ to $C$, loop around $C$ an arbitrary number of times ($k$ times), and decrease the cumulative path weight by $k \\cdot |w(C)|$.
  As $k \\to \\infty$, the total path weight approaches $-\\infty$:
  $$\\delta(s, v) = -\\infty$$
  In this scenario, a \"shortest\" path does not exist mathematically because path length is unbounded below.
- **Path Length Bound ($|V|-1$ Edges):**
  Any simple shortest path in a graph with $|V|$ vertices contains at most $|V|-1$ edges. If there are no negative cycles, every shortest path can be chosen to be simple.
  Bellman-Ford performs $|V|-1$ rounds of edge relaxations. By induction, after round $i$, the algorithm has determined the shortest path distances for all vertices whose shortest path consists of at most $i$ edges.
  After $|V|-1$ rounds, all shortest path distances are fully converged.
  However, if a reachable negative-weight cycle exists, paths can have an arbitrary number of edges, violating the convergence bound of $|V|-1$ passes.

##### 3. How Bellman-Ford Handles Negative Cycle Violations
- In many algorithms, violating a pre-condition leads to silent data corruption or infinite loops.
- Bellman-Ford is uniquely equipped with a **verification step** (a $|V|$-th pass):
  ```text
  for each edge (u, v) in E do:
      if d[v] > d[u] + w(u, v) then
          return false   // Negative cycle detected!
  return true
  ```
  - If the pre-condition holds (no reachable negative cycle), the algorithm returns `true` and the distances $d[v] = \\delta(s, v)$ are exact.
  - If the pre-condition is violated, distance estimates continue to decrease on the $|V|$-th pass ($d[v] > d[u] + w(u, v)$), allowing the algorithm to detect the violation and return `false`.
"""

# ---------------------------------------------------------------------------
# algo-2016-q5a
# ---------------------------------------------------------------------------
solutions["algo-2016-q5a"] = """### Solution

#### 1. Definition of Pre-condition
A **pre-condition** is a formal assertion, predicate, or constraint about program state, inputs, and environmental variables that must evaluate to **true** immediately prior to the invocation of an algorithm or program procedure.

In axiomatic program semantics (**Hoare Logic**), this contractual relationship is denoted by the Hoare Triple:
$$\\{P\\} \\, C \\, \\{Q\\}$$
where:
- **$P$ (Pre-condition):** The required state of the inputs before executing the command sequence $C$.
- **$C$ (Code / Algorithm):** The algorithmic transformation steps.
- **$Q$ (Post-condition):** The guaranteed state of the outputs after $C$ halts.

##### Key Principles of Pre-conditions:
1. **Contractual Pre-requisite:** The caller is obligated to provide arguments that satisfy the pre-condition $P$.
2. **Conditional Correctness Guarantee:** When $P$ is satisfied, the algorithm guarantees termination and output correctness satisfying $Q$.
3. **Consequences of Violation:** If $P$ is false upon entry, the algorithm makes no guarantees—it may loop indefinitely, crash, or produce corrupted outputs.

---

#### 2. Pre-conditions of the Bellman-Ford Algorithm
The Bellman-Ford algorithm computes Single-Source Shortest Paths (SSSP) from a distinguished source vertex $s$ to all other vertices in a weighted directed graph $G = (V, E, w)$.

The formal pre-conditions of the Bellman-Ford algorithm are:
1. **Valid Graph Structure:**
   The input $G = (V, E)$ must be a finite directed graph where $V$ is non-empty ($|V| \\ge 1$) and $E$ is finite.
2. **Real-Valued Edge Weights:**
   Every edge $(u, v) \\in E$ is assigned a real-valued weight $w(u, v) \\in \\mathbb{R}$.
   *(Negative weights $w(u, v) < 0$ are explicitly permissible).*
3. **Valid Source Vertex:**
   The source vertex $s$ must be an element of $V$ ($s \\in V$).
4. **Absence of Reachable Negative-Weight Cycles (for SSSP Distances):**
   The graph $G$ must not contain any directed cycle $C = \\langle v_0, v_1, \\dots, v_k = v_0 \\rangle$ reachable from source $s$ such that the sum of edge weights is strictly negative:
   $$w(C) = \\sum_{i=1}^k w(v_{i-1}, v_i) < 0$$

---

#### 3. Detailed Explanation of the Pre-conditions

##### 1. Why are Negative Edge Weights Allowed?
- Unlike **Dijkstra's algorithm**, which relies on a greedy strategy requiring non-negative edge weights ($\\forall e \\in E, w(e) \\ge 0$) to guarantee that vertices added to the solved set are final, Bellman-Ford uses a dynamic programming approach based on **edge relaxation**.
- Because it systematically relaxes all $|E|$ edges $|V|-1$ times, it does not assume that shortest paths only grow by non-negative increments. Consequently, individual negative edge weights are handled correctly.

##### 2. Why Must There Be No Reachable Negative-Weight Cycles?
- **Unbounded Path Weights ($-\\infty$):**
  If there is a cycle $C$ reachable from $s$ whose total edge weight is negative ($w(C) < 0$), an agent can start at $s$, reach $C$, loop through $C$ repeatedly ($k$ times), and reduce the total path weight by $k \\cdot |w(C)|$.
  As $k \\to \\infty$, the total path weight approaches $-\\infty$:
  $$\\delta(s, v) = -\\infty$$
  In this case, the concept of a \"shortest\" path is mathematically ill-defined because one can always construct an even shorter path by traversing the negative cycle one more time.
- **Bound on Simple Paths ($|V|-1$ Edges):**
  Any simple path in a graph with $|V|$ vertices contains at most $|V|-1$ edges. If there are no negative-weight cycles, any shortest path can be chosen to be simple (free of cycles).
  By induction, the $i$-th pass of edge relaxation in Bellman-Ford finds all shortest paths consisting of at most $i$ edges.
  After $|V|-1$ passes, all shortest paths are fully converged.
  However, if a reachable negative-weight cycle exists, paths can contain an arbitrary number of edges, violating the convergence property.

##### 3. Handling Pre-condition Violations (Negative Cycle Detection)
- While violating a pre-condition usually leads to disastrous failure, Bellman-Ford has a built-in detection pass (the $|V|$-th pass):
  ```text
  for each edge (u, v) in E do:
      if d[v] > d[u] + w(u, v) then
          return false   // Negative-weight cycle detected!
  return true
  ```
  - If the pre-condition holds (no reachable negative cycles), the algorithm returns `true` and the distances $d[v] = \\delta(s, v)$ are exact.
  - If the pre-condition is violated, distance estimates continue to decrease on the $|V|$-th pass ($d[v] > d[u] + w(u, v)$), allowing the algorithm to detect the violation and return `false`.
"""

data = {
    "topic_id": 10,
    "keyword": "#AlgorithmCorrectness",
    "solutions": solutions
}

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
    f.write("\n")

print(f"Successfully wrote {len(solutions)} solutions to {OUTPUT_FILE}")
