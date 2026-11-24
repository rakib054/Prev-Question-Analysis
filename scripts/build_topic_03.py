import json
import os

solutions = {}

# -----------------------------------------------------------------------------
# 1. algo-2024-q1a
# -----------------------------------------------------------------------------
solutions["algo-2024-q1a"] = """### Solution

---

#### Part 1: Basic Criteria of an Algorithm
An **algorithm** is any well-defined computational procedure that takes some value (or set of values) as input and produces some value (or set of values) as output to accomplish a specific task.

According to **Horowitz, Sahni, and Rajasekaran** (*Fundamentals of Computer Algorithms*) and **Donald Knuth** (*The Art of Computer Programming*), every algorithm must satisfy the following **five fundamental criteria**:

1. **Input:**
   - An algorithm must have **zero or more** quantities externally supplied.
   - *Explanation:* An algorithm may receive data from external sources (e.g., user input, files, network). If it requires zero inputs, it operates on built-in constants or predefined formulas (e.g., generating the first 10 terms of the Fibonacci sequence or printing $\\pi$).

2. **Output:**
   - An algorithm must produce **at least one** quantity as a result.
   - *Explanation:* The output is the solution to the computational problem and must bear a definite mathematical relationship to the input. A procedure that produces no observable output or state change serves no computational purpose.

3. **Definiteness (Unambiguity):**
   - Each instruction must be completely **clear, precise, and unambiguous**.
   - *Explanation:* Every operational step must have only one possible interpretation. There should be no vagueness about what operation to perform next.
   - *Example of violation:* Operations such as division by zero ($\\frac{x}{0}$) or vague instructions like *\"add a few numbers\"* violate definiteness.

4. **Finiteness:**
   - The algorithm must **terminate after a finite number of steps** for all valid input cases.
   - *Explanation:* The execution trace must not continue infinitely. If a procedure enters an infinite loop for any valid input, it is classified as a *computational method* or an *infinite process* (e.g., an operating system kernel or server daemon), but **not** an algorithm.

5. **Effectiveness:**
   - Every instruction must be sufficiently **basic and feasible** that it can, in principle, be carried out exactly in a finite amount of time by a person using pencil and paper.
   - *Explanation:* Operations must be practically computable. Instructions requiring infinite precision or solving undecidable problems (such as the Turing Halting Problem) violate effectiveness.

---

#### Part 2: Sorting Performance Comparison on Two Different Computers

##### 1. Problem Specification & Given Data
Two sorting algorithms are run on two distinct computers to sort a large dataset:

- **Computer C1 (Supercomputer):**
  - Processing Speed $S_1 = 10^{10} \\text{ instructions/second}$.
  - Algorithm: **Bubble Sort**.
  - Total Instructions: $T_{\\text{Bubble}}(n) = 4n^2$.
- **Computer C2 (Modest Personal Computer):**
  - Processing Speed $S_2 = 10^7 \\text{ instructions/second}$.
  - Algorithm: **Quick Sort**.
  - Total Instructions: $T_{\\text{Quick}}(n) = 30n \\log_2 n$.
- **Dataset Size:**
  $$n = 2 \\times 10^7 \\text{ elements}$$

---

##### 2. Step-by-Step Instruction and Execution Time Calculation

###### A. Computer C1 Running Bubble Sort
1. **Total Instructions Required:**
   $$n = 2 \\times 10^7$$
   $$n^2 = (2 \\times 10^7)^2 = 4 \\times 10^{14}$$
   $$T_{\\text{Bubble}}(n) = 4n^2 = 4 \\times (4 \\times 10^{14}) = 1.6 \\times 10^{15} \\text{ instructions}$$

2. **Execution Time ($t_1$):**
   $$t_1 = \\frac{T_{\\text{Bubble}}(n)}{S_1} = \\frac{1.6 \\times 10^{15} \\text{ instructions}}{10^{10} \\text{ instructions/second}} = 1.6 \\times 10^5 \\text{ seconds}$$

3. **Conversion to Hours and Days:**
   $$t_1 = 160,000 \\text{ seconds}$$
   $$t_1 = \\frac{160,000}{3,600} \\approx 44.444 \\text{ hours} \\approx 44 \\text{ hours, } 26 \\text{ minutes, } 40 \\text{ seconds}$$
   $$t_1 \\approx \\frac{44.444}{24} \\approx 1.852 \\text{ days}$$

###### B. Computer C2 Running Quick Sort
1. **Evaluation of $\\log_2 n$:**
   $$\\log_2(2 \\times 10^7) = \\log_2 2 + \\log_2(10^7) = 1 + 7 \\log_2 10$$
   Using $\\log_2 10 = \\frac{\\ln 10}{\\ln 2} \\approx 3.32192809$:
   $$\\log_2(2 \\times 10^7) = 1 + 7 \\times 3.32192809 = 1 + 23.25349666 = 24.25349666$$

2. **Total Instructions Required:**
   $$T_{\\text{Quick}}(n) = 30n \\log_2 n = 30 \\times (2 \\times 10^7) \\times 24.25349666$$
   $$= 60 \\times 10^7 \\times 24.25349666 = 6 \\times 10^8 \\times 24.25349666 \\approx 1.4552098 \\times 10^{10} \\text{ instructions}$$

3. **Execution Time ($t_2$):**
   $$t_2 = \\frac{T_{\\text{Quick}}(n)}{S_2} = \\frac{1.4552098 \\times 10^{10} \\text{ instructions}}{10^7 \\text{ instructions/second}} \\approx 1,455.21 \\text{ seconds}$$

4. **Conversion to Minutes:**
   $$t_2 = \\frac{1,455.21}{60} \\approx 24.2535 \\text{ minutes} \\approx 24 \\text{ minutes, } 15 \\text{ seconds}$$

---

##### 3. Determination of Which Algorithm Finishes First
- **Execution Time of Quick Sort on C2:** $\\approx 24.25 \\text{ minutes}$ (or $1,455.21 \\text{ s}$).
- **Execution Time of Bubble Sort on C1:** $\\approx 44.44 \\text{ hours}$ (or $160,000 \\text{ s}$).

$$\\mathbf{t_2 \\ll t_1}$$

**Quick Sort executed on Computer C2 finishes first by a massive margin.**

##### Speedup Ratio:
$$\\text{Speed Ratio} = \\frac{t_1}{t_2} = \\frac{160,000 \\text{ s}}{1,455.21 \\text{ s}} \\approx 109.95 \\approx 110$$

Even though Computer C2 is a substantially slower machine, **Quick Sort on C2 completes the sorting task approximately $110$ times faster than Bubble Sort on Computer C1.**

---

##### 4. Justification Based on Algorithm Efficiency and Hardware Improvement

| Metric | Computer C1 (Bubble Sort) | Computer C2 (Quick Sort) | Comparison Ratio |
| :--- | :--- | :--- | :--- |
| **Hardware Clock Speed** | $10^{10} \\text{ instructions/s}$ | $10^7 \\text{ instructions/s}$ | C1 is $\\mathbf{1,000\\times}$ faster |
| **Asymptotic Complexity** | $\\mathcal{O}(n^2)$ | $\\mathcal{O}(n \\log n)$ | Quick Sort is asymptotically superior |
| **Total Instructions ($n = 2 \\times 10^7$)** | $1.6 \\times 10^{15}$ | $1.455 \\times 10^{10}$ | Bubble Sort executes $\\mathbf{110,000\\times}$ more instructions |
| **Total Execution Time** | $\\mathbf{44.44 \\text{ hours}}$ | $\\mathbf{24.25 \\text{ minutes}}$ | C2 finishes $\\mathbf{110\\times}$ faster |

###### Theoretical Justification:
1. **Asymptotic Order of Growth Dominates Hardware Clock Speed:**
   - Hardware improvement increases the execution rate by a **constant factor multiplier** ($k = 1,000$).
   - In contrast, algorithmic efficiency is governed by the **asymptotic growth rate** $f(n)$.
   - Mathematically, consider the ratio of execution times as $n \\to \\infty$:
     $$\\lim_{n \\to \\infty} \\frac{t_1(n)}{t_2(n)} = \\lim_{n \\to \\infty} \\frac{\\frac{4n^2}{S_1}}{\\frac{30n \\log_2 n}{S_2}} = \\left(\\frac{4 S_2}{30 S_1}\\right) \\lim_{n \\to \\infty} \\frac{n}{\\log_2 n} = \\left(\\frac{4 \\times 10^7}{30 \\times 10^{10}}\\right) \\lim_{n \\to \\infty} \\frac{n}{\\log_2 n} = \\frac{4}{30,000} \\lim_{n \\to \\infty} \\frac{n}{\\log_2 n} = \\infty$$
   - Because the limit is $\\infty$, no constant factor hardware speedup can ever compensate for an asymptotically inferior algorithm as $n$ scales.

2. **Diminishing Returns of Raw Hardware Scaling:**
   - If we buy a computer that is $100\\times$ faster, Bubble Sort ($O(n^2)$) can only handle an input that is $\\sqrt{100} = 10\\times$ larger in the same timeframe.
   - For Quick Sort ($O(n \\log n)$), a $100\\times$ faster computer allows sorting nearly $100\\times$ larger inputs.
   - Therefore, **algorithmic design and asymptotic efficiency are fundamentally more critical than hardware improvements** for large-scale computation."""

# -----------------------------------------------------------------------------
# 2. algo-2023-q2b
# -----------------------------------------------------------------------------
solutions["algo-2023-q2b"] = """### Solution

---

#### 1. Given Matrix Multiplication Algorithm
The standard matrix multiplication algorithm for multiplying an $m \\times n$ matrix $a$ and an $n \\times p$ matrix $b$ to produce an $m \\times p$ matrix $c$ is:

```text
Algorithm Mult(a, b, c, m, n, p) {
    for i := 1 to m do
        for j := 1 to p do {
            c[i,j] := 0;
            for k := 1 to n do
                c[i,j] := c[i,j] + a[i,k] * b[k,j];
        }
}
```

---

#### 2. Step Count Analysis of the Original Algorithm
We use the **Tabular Method** (from Horowitz & Sahni, *Fundamentals of Computer Algorithms*) to determine the exact step count:
- $s/e$: Steps per execution of the statement.
- **Frequency**: Total number of times the statement is executed.
- **Total Steps**: $s/e \\times \\text{Frequency}$.

| Statement | $s/e$ | Frequency | Total Steps |
| :--- | :---: | :---: | :--- |
| `Algorithm Mult(a, b, c, m, n, p) {` | 0 | 1 | 0 |
| `for i := 1 to m do` | 1 | $m + 1$ | $m + 1$ |
| `    for j := 1 to p do {` | 1 | $m(p + 1) = mp + m$ | $mp + m$ |
| `        c[i,j] := 0;` | 1 | $m \\times p = mp$ | $mp$ |
| `        for k := 1 to n do` | 1 | $mp(n + 1) = mnp + mp$ | $mnp + mp$ |
| `            c[i,j] := c[i,j] + a[i,k] * b[k,j];` | 1 | $m \\times p \\times n = mnp$ | $mnp$ |
| `    }` | 0 | 0 | 0 |
| `}` | 0 | 0 | 0 |
| **Total Steps ($S_1$)** | | | **$2mnp + 3mp + 2m + 1$** |

##### Detailed Derivation of $S_1$:
$$S_1 = (m + 1) + (mp + m) + mp + (mnp + mp) + mnp$$
$$S_1 = 2mnp + (mp + mp + mp) + (m + m) + 1$$
$$S_1 = 2mnp + 3mp + 2m + 1$$

---

#### 3. Step Count Analysis of the Interchanged Algorithm
Now consider interchanging the two outermost loops ($i$ and $j$), so that $j$ iterates from $1$ to $p$ in the outermost loop, and $i$ iterates from $1$ to $m$ in the inner loop:

```text
Algorithm Mult_Interchanged(a, b, c, m, n, p) {
    for j := 1 to p do
        for i := 1 to m do {
            c[i,j] := 0;
            for k := 1 to n do
                c[i,j] := c[i,j] + a[i,k] * b[k,j];
        }
}
```

Let us evaluate the step count table for `Mult_Interchanged`:

| Statement | $s/e$ | Frequency | Total Steps |
| :--- | :---: | :---: | :--- |
| `Algorithm Mult_Interchanged(...) {` | 0 | 1 | 0 |
| `for j := 1 to p do` | 1 | $p + 1$ | $p + 1$ |
| `    for i := 1 to m do {` | 1 | $p(m + 1) = mp + p$ | $mp + p$ |
| `        c[i,j] := 0;` | 1 | $p \\times m = mp$ | $mp$ |
| `        for k := 1 to n do` | 1 | $pm(n + 1) = mnp + mp$ | $mnp + mp$ |
| `            c[i,j] := c[i,j] + a[i,k] * b[k,j];` | 1 | $p \\times m \\times n = mnp$ | $mnp$ |
| `    }` | 0 | 0 | 0 |
| `}` | 0 | 0 | 0 |
| **Total Steps ($S_2$)** | | | **$2mnp + 3mp + 2p + 1$** |

##### Detailed Derivation of $S_2$:
$$S_2 = (p + 1) + (mp + p) + mp + (mnp + mp) + mnp$$
$$S_2 = 2mnp + (mp + mp + mp) + (p + p) + 1$$
$$S_2 = 2mnp + 3mp + 2p + 1$$

---

#### 4. Comparison and Exact Mathematical Condition

We subtract $S_2$ from $S_1$ to find the net reduction in executed steps:
$$\\Delta S = S_1 - S_2 = (2mnp + 3mp + 2m + 1) - (2mnp + 3mp + 2p + 1)$$
$$\\Delta S = 2m - 2p = 2(m - p)$$

##### Profitability Analysis:
- **Case 1: When $m > p$:**
  $$\\Delta S = 2(m - p) > 0 \\implies S_1 > S_2$$
  The interchanged algorithm executes strictly fewer steps. The net savings is **$2(m - p)$ steps**.
  $\\implies$ **It is profitable to interchange the two outermost loops.**

- **Case 2: When $p > m$:**
  $$\\Delta S = 2(m - p) < 0 \\implies S_1 < S_2$$
  The original algorithm executes fewer steps. Interchanging would increase execution overhead by $2(p - m)$ steps.
  $\\implies$ **It is NOT profitable to interchange; keep the original loop order.**

- **Case 3: When $m = p$:**
  $$\\Delta S = 2(m - p) = 0 \\implies S_1 = S_2 = 2mn^2 + 3m^2 + 2m + 1$$
  Both loop configurations yield the exact same step count.

---

#### 5. Conclusion
> **Precise Condition:**
> It is profitable to interchange the two outermost `for` loops if and only if:
> $$\\mathbf{m > p}$$
> That is, when the number of rows of matrix $a$ ($m$) is strictly greater than the number of columns of matrix $b$ ($p$). By placing the loop with the smaller bound ($p$) as the outermost loop, the initialization and testing overhead of the outermost loop header is reduced, saving exactly **$2(m - p)$ instruction steps**."""

# -----------------------------------------------------------------------------
# 3. algo-2022-q1b
# -----------------------------------------------------------------------------
solutions["algo-2022-q1b"] = """### Solution

---

#### Problem Formulation
We are given an array $H[1 \\dots n]$ representing the heights of $n$ students in a class. We must design an algorithm with optimal worst-case asymptotic time complexity to determine if there exist two students $i \\ne j$ such that $H[i] = H[j]$ (the **Element Uniqueness Problem**).

We analyze this problem under two distinct real-world measurement scenarios:
1. **Case (i):** The smallest measure is centimeter (discrete, bounded integers).
2. **Case (ii):** There is no such limit (continuous, arbitrary precision real numbers).

---

#### Case (i): The Smallest Measure is Centimeter

##### 1. Problem Characteristics
When the smallest measure is a centimeter, heights are discrete integer quantities. In any human population, student heights fall within a strictly bounded physical range:
$$H[i] \\in [h_{\\min}, h_{\\max}]$$
Typically, $h_{\\min} \\approx 50 \\text{ cm}$ (or $100 \\text{ cm}$) and $h_{\\max} \\approx 250 \\text{ cm}$.
The range of distinct possible integer heights is:
$$K = h_{\\max} - h_{\\min} + 1 \\le 200 \\text{ to } 300$$
Since $K$ is a small, fixed constant independent of $n$, we can use non-comparison based techniques (direct addressing / hash map / counting array) and the **Pigeonhole Principle**.

##### 2. Algorithmic Design
- **Pigeonhole Principle Optimization:**
  If the number of students $n > K$, then by the **Pigeonhole Principle**, there are more students (pigeons) than distinct possible height values (pigeonholes). Therefore, at least two students **must** share the same height. We can immediately return `true` in $\\mathcal{O}(1)$ time!
- **Direct-Addressing / Boolean Array Approach:**
  For $n \\le K$, allocate a boolean array `seen` of size $K$, initialized to `false`. Iterate through the students: if `seen[H[i]]` is already `true`, a duplicate is found; otherwise, set `seen[H[i]] = true`.

##### 3. Pseudocode
```text
Algorithm HasDuplicateHeight_Discrete(H, n, h_min, h_max):
    // K is the number of possible discrete centimeter values
    K = h_max - h_min + 1

    // Step 1: Pigeonhole Principle Check
    if n > K then
        return true    // Guaranteed duplicate exists

    // Step 2: Allocate Boolean direct-address table
    declare boolean array seen[h_min ... h_max], initialized to false

    // Step 3: Single Linear Scan
    for i = 1 to n do:
        height = H[i]
        if seen[height] == true then
            return true    // Duplicate height found
        seen[height] = true

    return false           // All heights are distinct
```

##### 4. Complexity Analysis
- **Worst-Case Time Complexity:**
  - If $n > K$: $\\mathcal{O}(1)$ time.
  - If $n \\le K$: Initializing the boolean array takes $\\mathcal{O}(K)$ time, and the loop processes at most $n$ students, each taking $\\mathcal{O}(1)$ time.
  - Total time: $\\mathcal{O}(n + K)$. Since $K$ is a bounded constant ($K \\le 300$), this simplifies to:
    $$\\mathbf{\\mathcal{O}(n)} \\quad (\\text{or } \\mathcal{O}(1) \\text{ when } n > K)$$
- **Worst-Case Space Complexity:**
  - Auxiliary boolean array of size $K$:
    $$\\mathbf{\\mathcal{O}(K) = \\mathcal{O}(1)} \\quad (\\text{constant space})$$

---

#### Case (ii): There is No Such Limit (Each Measure is Precise)

##### 1. Problem Characteristics
When height measurements have infinite precision (continuous real numbers $H[i] \\in \\mathbb{R}$), no two measurements can be mapped into a small finite range of buckets.
Thus, the problem is identical to the classic **Element Uniqueness Problem** over the real domain in the **Comparison / Algebraic Computation Tree Model**.

##### 2. Theoretical Lower Bound
- In 1983, **Michael Ben-Or** proved using algebraic computation trees that any algorithm determining whether $n$ real numbers are all distinct requires at least:
  $$\\mathbf{\\Omega(n \\log n)}$$
  operations in the worst case.
- Thus, no comparison-based algorithm can solve this problem in $o(n \\log n)$ time.

##### 3. Algorithmic Design (Sort and Scan)
An asymptotically optimal algorithm is designed in two stages:
1. **Sort the array $H[1 \\dots n]$** using an optimal worst-case comparison-based sorting algorithm, specifically **Merge Sort** or **Heap Sort**, which runs in $\\Theta(n \\log n)$ time in all cases.
2. **Linear Scan:** Once sorted, identical heights must occupy adjacent positions ($H[i] = H[i+1]$). A single scan from $i = 1$ to $n-1$ determines whether any adjacent pair is equal.

##### 4. Pseudocode
```text
Algorithm HasDuplicateHeight_Continuous(H, n):
    // Step 1: Sort the array using an optimal worst-case comparison sort
    MergeSort(H, 1, n)    // Takes Theta(n log n) time

    // Step 2: Linear scan of adjacent elements
    for i = 1 to n - 1 do:
        if H[i] == H[i + 1] then
            return true    // Duplicate height detected

    return false           // All heights are strictly distinct
```

##### 5. Complexity Analysis
- **Worst-Case Time Complexity:**
  - Sorting: $\\Theta(n \\log n)$ using Merge Sort or Heap Sort.
  - Scanning: $\\Theta(n)$ element comparisons.
  - Total Time Complexity:
    $$T(n) = \\Theta(n \\log n) + \\Theta(n) = \\mathbf{\\Theta(n \\log n)}$$
  - Since this matches the theoretical lower bound $\\Omega(n \\log n)$, this algorithm is **asymptotically optimal**.
- **Worst-Case Space Complexity:**
  - If **Merge Sort** is used: $\\mathcal{O}(n)$ auxiliary space for merge buffers.
  - If **Heap Sort** is used: $\\mathbf{\\mathcal{O}(1)}$ auxiliary space (in-place sorting).

---

#### Summary Comparison Table

| Case | Nature of Height Data | Optimal Algorithm | Worst-Case Time | Worst-Case Space | Optimality Justification |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **(i) Centimeter Limit** | Discrete bounded integers ($K \\le 300$) | Direct Addressing + Pigeonhole Principle | $\\mathbf{\\mathcal{O}(n)}$ (or $\\mathcal{O}(1)$) | $\\mathcal{O}(1)$ | Avoids comparisons; exploits bounded domain $K = O(1)$ |
| **(ii) No Limit (Precise)** | Arbitrary continuous real numbers | Heap Sort / Merge Sort + Linear Scan | $\\mathbf{\\Theta(n \\log n)}$ | $\\mathcal{O}(1)$ (Heap Sort) / $\\mathcal{O}(n)$ (Merge Sort) | Matches Ben-Or's $\\Omega(n \\log n)$ information-theoretic lower bound |"""

# -----------------------------------------------------------------------------
# 4. algo-2022-q1c
# -----------------------------------------------------------------------------
solutions["algo-2022-q1c"] = """### Solution

---

#### Part 1: What is Time Complexity?
The **time complexity** of an algorithm is the amount of computational time it requires to run to completion as a mathematical function of its input size $n$, denoted as $T(n)$.

Formally (Horowitz & Sahni, *Fundamentals of Computer Algorithms*), the total time taken by an algorithm is decomposed into two phases:
$$T(P) = \\text{Compile Time} + \\text{Run Time } T_P(n)$$

1. **Compile Time:**
   - The time required by the compiler to translate the source code into executable machine code.
   - It is independent of the input instance characteristics (such as the number of elements $n$) and is executed only once.
2. **Run Time ($T_P(n)$):**
   - The execution time of the compiled program on an input instance of size $n$.
   - Since execution time in seconds depends heavily on the CPU clock rate, memory cache, operating system, and compiler optimizations, algorithm theory abstracts run time by counting the **number of basic operations or program steps** executed.

Time complexity is classified into:
- **Worst-case Time ($T_{\\max}(n)$):** Maximum number of steps executed over any input of size $n$.
- **Average-case Time ($T_{\\text{avg}}(n)$):** Expected number of steps over all valid inputs of size $n$, assuming an input probability distribution.
- **Best-case Time ($T_{\\min}(n)$):** Minimum number of steps executed on any input of size $n$.

---

#### Part 2: How to Calculate Time Complexity?
There are two primary systematic methods to determine the step count of an algorithm:

##### Method 1: Count Variable Incrementation (Program Instrumentation)
- A global integer variable `count` is initialized to $0$ at the start of the algorithm.
- Statements that increment `count` by the number of steps executed (e.g., `count = count + 1`) are systematically inserted into the pseudocode.
- The final value of `count` as a function of $n$ represents the total step count.

##### Method 2: Tabular Method (Step Count Table)
- Construct a table with four columns:
  1. **Statement:** The code instruction.
  2. **Steps per execution ($s/e$):** The number of basic steps performed each time that line is executed (e.g., 1 for simple assignment/comparison, 0 for comments and declarations).
  3. **Frequency:** The total number of times the statement is executed as a function of $n$.
  4. **Total Steps:** Product of $s/e$ and Frequency ($s/e \\times \\text{Frequency}$).
- Sum the total steps across all lines to obtain the closed-form polynomial $T(n)$.
- Apply asymptotic notations ($\\Theta, \\mathcal{O}, \\Omega$) by identifying the dominant leading term and discarding lower-order terms and constant coefficients.

---

#### Part 3: Running Time Analysis of the Given Code Segment

##### Given Code:
```text
for x = 1 to n do
begin
    y = x;
    while y > 1 do
        y = y / 2;
end
```

##### 1. Detailed Step-by-Step Execution Analysis
- **Outer Loop:** The variable $x$ iterates from $1$ to $n$, executing the loop body exactly $n$ times. The loop test $x \\le n$ is evaluated $n + 1$ times.
- **Inner Loop Setup:** In each iteration of the outer loop, $y$ is initialized to the current value of $x$: `y = x`.
- **Inner While Loop:**
  - In each iteration of the while loop, the condition `y > 1` is tested, and $y$ is halved: $y = \\lfloor y / 2 \\rfloor$.
  - For a given value of $x$, after $k$ divisions, the value of $y$ becomes $\\lfloor x / 2^k \\rfloor$.
  - The loop terminates as soon as $y \\le 1$:
    $$\\frac{x}{2^k} \\le 1 \\implies 2^k \\ge x \\implies k = \\lfloor \\log_2 x \\rfloor$$
  - Thus, for a specific value of $x$, the while loop body `y = y/2` executes exactly:
    $$\\text{Iterations}(x) = \\lfloor \\log_2 x \\rfloor \\text{ times}$$
  - The condition test `while y > 1 do` is evaluated one additional time (the failing test), executing:
    $$\\lfloor \\log_2 x \\rfloor + 1 \\text{ times}$$

##### 2. Step Count Table (Tabular Method)

| Line | Statement | $s/e$ | Frequency | Total Steps |
| :--- | :--- | :---: | :---: | :--- |
| 1 | `for x = 1 to n do` | 1 | $n + 1$ | $n + 1$ |
| 2 | `begin` | 0 | 0 | 0 |
| 3 | `    y = x;` | 1 | $n$ | $n$ |
| 4 | `    while y > 1 do` | 1 | $\\sum_{x=1}^n (\\lfloor \\log_2 x \\rfloor + 1)$ | $\\sum_{x=1}^n \\lfloor \\log_2 x \\rfloor + n$ |
| 5 | `        y = y/2;` | 1 | $\\sum_{x=1}^n \\lfloor \\log_2 x \\rfloor$ | $\\sum_{x=1}^n \\lfloor \\log_2 x \\rfloor$ |
| 6 | `end` | 0 | 0 | 0 |
| **Total** | | | | **$T(n) = 2 \\sum_{x=1}^n \\lfloor \\log_2 x \\rfloor + 3n + 1$** |

---

##### 3. Mathematical Evaluation of the Summation $\\sum_{x=1}^n \\log_2 x$

To find the asymptotic order in $\\Theta$-notation, we evaluate the sum:
$$S(n) = \\sum_{x=1}^n \\lfloor \\log_2 x \\rfloor$$

We evaluate the exact asymptotic bounds using two standard methods:

###### Method A: Factorial & Stirling's Approximation
$$\\sum_{x=1}^n \\log_2 x = \\log_2(1 \\times 2 \\times 3 \\times \\dots \\times n) = \\log_2(n!)$$
Using Stirling's Approximation ($n! \\approx \\sqrt{2\\pi n} \\left(\\frac{n}{e}\\right)^n$):
$$\\log_2(n!) = \\log_2\\left(\\sqrt{2\\pi n}\\right) + n \\log_2\\left(\\frac{n}{e}\\right)$$
$$= \\frac{1}{2}\\log_2(2\\pi n) + n \\log_2 n - n \\log_2 e$$
$$= n \\log_2 n - n \\log_2 e + \\mathcal{O}(\\log n) = \\mathbf{\\Theta(n \\log n)}$$

###### Method B: Integral Bounding
Since $\\log_2 x$ is a monotonically increasing function for $x \\ge 1$:
$$\\int_{1}^n \\log_2 x \\, dx \\le \\sum_{x=1}^n \\log_2 x \\le \\int_{1}^{n+1} \\log_2 x \\, dx$$

Evaluating the definite integral:
$$\\int \\log_2 x \\, dx = \\frac{1}{\\ln 2} \\int \\ln x \\, dx = \\frac{1}{\\ln 2} (x \\ln x - x) = x \\log_2 x - x \\log_2 e$$
$$\\int_{1}^n \\log_2 x \\, dx = \\left[ x \\log_2 x - x \\log_2 e \\right]_1^n = n \\log_2 n - n \\log_2 e + \\log_2 e = \\Theta(n \\log n)$$

###### Method C: Asymptotic Partitioning (Lower Bound Verification)
$$\\sum_{x=1}^n \\log_2 x \\ge \\sum_{x=\\lceil n/2 \\rceil}^n \\log_2 x \\ge \\sum_{x=\\lceil n/2 \\rceil}^n \\log_2(n/2) = \\frac{n}{2} (\\log_2 n - 1) = \\frac{n}{2}\\log_2 n - \\frac{n}{2} = \\Omega(n \\log n)$$
And trivially:
$$\\sum_{x=1}^n \\log_2 x \\le \\sum_{x=1}^n \\log_2 n = n \\log_2 n = \\mathcal{O}(n \\log n)$$
Since the sum is both $\\Omega(n \\log n)$ and $\\mathcal{O}(n \\log n)$, it is strictly $\\Theta(n \\log n)$.

---

##### 4. Final Conclusion
Substituting $S(n) = \\Theta(n \\log n)$ back into the total step count:
$$T(n) = 2 \\Theta(n \\log n) + 3n + 1 = \\mathbf{\\Theta(n \\log n)}$$

The running time of the given code segment in $\\Theta$-notation is:
$$\\mathbf{\\Theta(n \\log n)}$$"""

# -----------------------------------------------------------------------------
# 5. algo-2022-q1d (and repeated in 2021-q1c, 2019-q1a, 2017-q2c, 2016-q4a)
# -----------------------------------------------------------------------------
perf_analysis_vs_measurement = """### Solution

---

#### 1. Fundamental Conceptual Definitions
In algorithm design and performance evaluation (Horowitz, Sahni & Rajasekaran, *Fundamentals of Computer Algorithms*, Section 1.3), assessing an algorithm's resource consumption is divided into two distinct, complementary phases:

1. **Performance Analysis (A Priori Estimates):**
   - **Definition:** The theoretical, mathematical evaluation of the space and time complexity of an algorithm conducted **before** implementation and execution on a physical machine.
   - **Goal:** To obtain machine-independent asymptotic bounds (using $\\mathcal{O}, \\Omega, \\Theta$) that describe how resource requirements scale as the problem size $n \\to \\infty$.
2. **Performance Measurement (A Posteriori Testing):**
   - **Definition:** The empirical, experimental measurement of the actual execution time (in seconds/milliseconds) and memory consumption (in bytes/kilobytes) of a compiled program running on a **physical computer** using concrete benchmark datasets.
   - **Goal:** To evaluate real-world execution speed, cache performance, and system throughput on specific hardware and software configurations.

```
+----------------------------------------------------------------------------+
|                          ALGORITHM LIFECYCLE                                |
|                                                                            |
|  [Design Phase]                     [Implementation & Testing Phase]       |
|         |                                          |                       |
|         v                                          v                       |
|  PERFORMANCE ANALYSIS               PERFORMANCE MEASUREMENT                |
|  - A Priori (Before coding)         - A Posteriori (After coding)          |
|  - Mathematical / Theoretical       - Empirical / Experimental             |
|  - Machine-independent (O, Theta)   - Machine-dependent (seconds, bytes)   |
|  - Step counts, recurrences         - System clocks, profilers             |
+----------------------------------------------------------------------------+
```

---

#### 2. Detailed Comparison Table

| Dimension / Feature | Performance Analysis (A Priori) | Performance Measurement (A Posteriori) |
| :--- | :--- | :--- |
| **Phase in Lifecycle** | Conducted at **Design time** (prior to coding). | Conducted at **Run time / Testing phase** (after programming and compilation). |
| **Nature of Technique** | **Theoretical and Analytical:** Relies on discrete mathematics, summations, and recurrence relations. | **Empirical and Experimental:** Relies on running compiled code on test data suites. |
| **Hardware Dependency** | **Completely Hardware Independent:** Evaluates step counts regardless of CPU architecture, clock speed, cache size, or bus width. | **Strictly Hardware Dependent:** Measurements vary drastically across different processors, RAM speeds, and memory hierarchies. |
| **Software Dependency** | **Language & OS Independent:** Analyzes pseudocode logic; independent of compiler optimization flags, OS scheduling, or runtime environments. | **Strictly Software Dependent:** Results depend directly on programming language, compiler optimizations (`-O2`, `-O3`), OS thread scheduling, and runtime garbage collection. |
| **Unit of Metric** | Abstract mathematical step count, primitive operation counts, and asymptotic notations ($\\mathcal{O}, \\Omega, \\Theta$). | Physical units: Elapsed wall-clock time (seconds, milliseconds), CPU cycles, and memory footprint (KB, MB). |
| **Input Domain** | Evaluates **all possible inputs** of arbitrary size $n$, categorizing behavior into Best, Average, and Worst cases. | Evaluates performance only on a **specific, finite set** of selected test data instances. |
| **Predictive Power** | High generality; reliably predicts how performance scales as input size $n$ grows toward infinity ($n \\to \\infty$). | Localized validity; accurately describes execution time only for tested datasets on that specific computer. |
| **Measurement Tools** | Pencil, paper, loop counting, recurrence tree, Master Theorem, mathematical induction. | System clock functions (`clock()`, `gettimeofday()`, `std::chrono`), profilers (gprof, Valgrind, perf). |
| **Cost & Practical Effort** | Requires mathematical analysis and algorithm expertise, but consumes zero computational hardware resources. | Requires writing correct source code, debugging, compiling, generating representative test data, and CPU execution time. |
| **Noise & Interference** | Completely immune to system noise, interrupts, multi-tasking, or cache misses. | Susceptible to measurement noise, background OS tasks, context switching, and cache warmup states. |

---

#### 3. Why Both Are Complementary in Practice
- **Performance Analysis** guides the algorithmic architect in choosing the fundamentally right approach. For example, it proves that Merge Sort ($\\mathcal{O}(n \\log n)$) will asymptotically outperform Bubble Sort ($\\mathcal{O}(n^2)$) for large inputs, regardless of hardware.
- **Performance Measurement** reveals the practical constants, cache locality, memory bandwidth bottlenecks, and instruction-level parallelism that theoretical analysis abstracts away. For small inputs ($n < 50$), measurement often reveals that Insertion Sort runs faster than Quick Sort due to lower constant overhead and better cache performance.
- Together, analysis guides the choice of scalable algorithms, while measurement guides low-level implementation tuning and system profiling."""

solutions["algo-2022-q1d"] = perf_analysis_vs_measurement
solutions["algo-2021-q1c"] = perf_analysis_vs_measurement
solutions["algo-2019-q1a"] = perf_analysis_vs_measurement
solutions["algo-2017-q2c"] = perf_analysis_vs_measurement
solutions["algo-2016-q4a"] = perf_analysis_vs_measurement

# -----------------------------------------------------------------------------
# 6. algo-2021-q3a
# -----------------------------------------------------------------------------
solutions["algo-2021-q3a"] = """### Solution

---

#### 1. Core Thesis
The **order of an algorithm** (its asymptotic growth rate, represented via Big-O notation $\\mathcal{O}(f(n))$) describes how execution time scales as the input size $n$ increases toward infinity.

While a faster processor reduces the constant factor of instruction execution time, the **order of growth** fundamentally governs whether an algorithm remains feasible as datasets scale. Asymptotic growth dominates hardware speed because hardware improvements provide only a fixed, constant-factor speedup, whereas an inferior algorithm's running time grows non-linearly and explodes.

---

#### 2. Mathematical Proof: Asymptotic Dominance Over Hardware Speed
Let us formalize this relationship mathematically:
- Let Algorithm $A$ have time complexity $T_A(n) = c_1 f_1(n)$ running on Computer $M_1$ with processing speed $S_1$ (instructions per second).
- Let Algorithm $B$ have time complexity $T_B(n) = c_2 f_2(n)$ running on Computer $M_2$ with processing speed $S_2$ (instructions per second).
- Suppose Computer $M_1$ is vastly faster than $M_2$, i.e., $S_1 = k \\cdot S_2$ where $k \\gg 1$ (e.g., $k = 1,000$ or $k = 1,000,000$).
- Suppose Algorithm $B$ has a superior asymptotic order than Algorithm $A$, i.e.:
  $$\\lim_{n \\to \\infty} \\frac{f_1(n)}{f_2(n)} = \\infty \\quad (\\text{for instance, } f_1(n) = n^2 \\text{ and } f_2(n) = n \\log_2 n)$$

The ratio of the physical execution times is:
$$\\lim_{n \\to \\infty} \\frac{\\text{Time}_A(n)}{\\text{Time}_B(n)} = \\lim_{n \\to \\infty} \\frac{c_1 f_1(n) / S_1}{c_2 f_2(n) / S_2} = \\left( \\frac{c_1 S_2}{c_2 S_1} \\right) \\lim_{n \\to \\infty} \\frac{f_1(n)}{f_2(n)} = \\left( \\frac{c_1}{c_2 \\cdot k} \\right) \\times \\infty = \\infty$$

##### Implication:
No matter how large the hardware speed advantage $k$ is, the limit always approaches infinity. There **always exists a threshold input size $n_0$** such that for all $n > n_0$, the superior algorithm running on the slower computer will execute strictly faster than the inferior algorithm running on the supercomputer!

---

#### 3. Concrete Numerical Demonstration: The Two-Computer Problem
To illustrate this concretely (from Lecture 3 and CLRS Section 1.2):
- **Supercomputer C1:**
  - Clock Speed: $S_1 = 10^{10} \\text{ instructions/s}$ (Executes $10 \\text{ billion instructions per second}$).
  - Algorithm: **Bubble Sort** with $T_1(n) = 4n^2$ instructions.
- **Personal Computer C2:**
  - Clock Speed: $S_2 = 10^7 \\text{ instructions/s}$ (Executes $10 \\text{ million instructions per second}$).
  - Hardware speed ratio: $\\frac{S_1}{S_2} = \\frac{10^{10}}{10^7} = 1,000$. (Supercomputer C1 is **$1,000\\times$ faster** in hardware).
  - Algorithm: **Quick Sort** with $T_2(n) = 30n \\log_2 n$ instructions.
- **Input Size:** $n = 2 \\times 10^7$ (20 million elements).

##### Execution Times:
1. **Bubble Sort on Supercomputer C1:**
   $$\\text{Instructions} = 4 \\times (2 \\times 10^7)^2 = 1.6 \\times 10^{15} \\text{ instructions}$$
   $$t_1 = \\frac{1.6 \\times 10^{15}}{10^{10}} = 160,000 \\text{ seconds} \\approx \\mathbf{44.44 \\text{ hours}} \\quad (\\approx 1.85 \\text{ days})$$

2. **Quick Sort on Personal Computer C2:**
   $$\\log_2(2 \\times 10^7) \\approx 24.2535$$
   $$\\text{Instructions} = 30 \\times (2 \\times 10^7) \\times 24.2535 \\approx 1.455 \\times 10^{10} \\text{ instructions}$$
   $$t_2 = \\frac{1.455 \\times 10^{10}}{10^7} \\approx 1,455.21 \\text{ seconds} \\approx \\mathbf{24.25 \\text{ minutes}}$$

##### The Verdict:
Despite running on hardware that is **$1,000$ times slower**, Quick Sort finishes in **24 minutes**, whereas Bubble Sort on the supercomputer takes **over 44 hours**! Quick Sort is **110 times faster**.

---

#### 4. Diminishing Returns: Solvable Problem Size Under Hardware Upgrades
Another profound perspective is to examine how much larger a problem size can be solved within a fixed time budget $T$ when processor speed is upgraded by a factor of $k$ (e.g., $k = 10\\times$ faster):

| Algorithm Complexity | Time Equation $T(n)$ | Solvable Size on Original CPU ($n$) | Solvable Size on $10\\times$ Faster CPU ($n'$) | Scalability Impact |
| :--- | :--- | :---: | :---: | :--- |
| **Linear: $\\mathcal{O}(n)$** | $c \\cdot n = T$ | $n$ | $n' = 10n$ | **$10\\times$ more data** processed |
| **Linearithmic: $\\mathcal{O}(n \\log n)$** | $c \\cdot n \\log n = T$ | $n$ | $n' \\approx 8.5n$ | **$\\approx 8.5\\times$ more data** processed |
| **Quadratic: $\\mathcal{O}(n^2)$** | $c \\cdot n^2 = T$ | $n$ | $n' = \\sqrt{10} n \\approx 3.16n$ | **Only $3.16\\times$ more data** processed |
| **Cubic: $\\mathcal{O}(n^3)$** | $c \\cdot n^3 = T$ | $n$ | $n' = \\sqrt[3]{10} n \\approx 2.15n$ | **Only $2.15\\times$ more data** processed |
| **Exponential: $\\mathcal{O}(2^n)$** | $c \\cdot 2^n = T$ | $n$ | $n' = n + \\log_2(10) \\approx n + 3.32$ | **Adds only $3$ elements!** |

##### Conclusion:
- For an exponential algorithm, multiplying processor speed by 10 increases the problem size we can solve by merely **$3$ elements**!
- Hardware improvements scale with diminishing returns for inefficient algorithms.
- Therefore, **the asymptotic order of an algorithm is fundamentally more important than the speed of the processor**."""

# -----------------------------------------------------------------------------
# 7. algo-2021-q4d (and 2016-q4b)
# -----------------------------------------------------------------------------
code_theta_solution = """### Solution

---

#### 1. Given Code Segment
```text
for x = 1 to n do
begin
    y = x;
    while y > 1 do
        y = y/2;
end
```

---

#### 2. Detailed Execution Analysis
We analyze the code from the innermost operation outward:

1. **Outer Loop:**
   - The variable $x$ takes values $1, 2, 3, \\dots, n$.
   - The loop body is executed $n$ times.
2. **Assignment:**
   - For each iteration of the outer loop, $y$ is initialized to $x$ (`y = x`).
3. **Inner While Loop:**
   - The while loop test checks `y > 1`.
   - In each iteration of the while loop body, $y$ is updated to $y/2$ (halved).
   - Trace for a given $x$:
     - Initial: $y = x$.
     - After 1st halving: $y = \\lfloor x / 2 \\rfloor$.
     - After 2nd halving: $y = \\lfloor x / 4 \\rfloor = \\lfloor x / 2^2 \\rfloor$.
     - After $k$-th halving: $y = \\lfloor x / 2^k \\rfloor$.
   - The loop terminates when $y \\le 1$:
     $$\\frac{x}{2^k} \\le 1 \\implies 2^k \\ge x \\implies k = \\lfloor \\log_2 x \\rfloor$$
   - Thus, for a given $x$, the inner loop body `y = y/2` executes exactly:
     $$\\text{Count}(x) = \\lfloor \\log_2 x \\rfloor \\text{ times}$$
   - The loop condition `while y > 1 do` executes $\\lfloor \\log_2 x \\rfloor + 1$ times.

---

#### 3. Step Count Table (Tabular Method)

| Statement | $s/e$ | Frequency | Total Steps |
| :--- | :---: | :---: | :--- |
| `for x = 1 to n do` | 1 | $n + 1$ | $n + 1$ |
| `begin` | 0 | 0 | 0 |
| `    y = x;` | 1 | $n$ | $n$ |
| `    while y > 1 do` | 1 | $\\sum_{x=1}^n (\\lfloor \\log_2 x \\rfloor + 1)$ | $\\sum_{x=1}^n \\lfloor \\log_2 x \\rfloor + n$ |
| `        y = y/2;` | 1 | $\\sum_{x=1}^n \\lfloor \\log_2 x \\rfloor$ | $\\sum_{x=1}^n \\lfloor \\log_2 x \\rfloor$ |
| `end` | 0 | 0 | 0 |
| **Total Steps** | | | **$T(n) = 2 \\sum_{x=1}^n \\lfloor \\log_2 x \\rfloor + 3n + 1$** |

---

#### 4. Asymptotic Evaluation of $\\sum_{x=1}^n \\lfloor \\log_2 x \\rfloor$

Let $S(n) = \\sum_{x=1}^n \\lfloor \\log_2 x \\rfloor$. We determine its exact asymptotic order:

##### A. Upper Bound:
$$\\sum_{x=1}^n \\lfloor \\log_2 x \\rfloor \\le \\sum_{x=1}^n \\log_2 n = n \\log_2 n = \\mathcal{O}(n \\log n)$$

##### B. Lower Bound:
Summing over the upper half of the range ($x = \\lceil n/2 \\rceil$ to $n$):
$$\\sum_{x=1}^n \\lfloor \\log_2 x \\rfloor \\ge \\sum_{x=\\lceil n/2 \\rceil}^n \\lfloor \\log_2(n/2) \\rfloor = \\left( \\frac{n}{2} \\right) (\\lfloor \\log_2 n \\rfloor - 1) = \\frac{n}{2}\\log_2 n - \\mathcal{O}(n) = \\Omega(n \\log n)$$

##### C. Exact Factorial Form via Stirling's Approximation:
$$\\sum_{x=1}^n \\log_2 x = \\log_2(n!) = n \\log_2 n - n \\log_2 e + \\Theta(\\log n) = \\Theta(n \\log n)$$

Since the sum is both $\\mathcal{O}(n \\log n)$ and $\\Omega(n \\log n)$:
$$\\sum_{x=1}^n \\lfloor \\log_2 x \\rfloor = \\Theta(n \\log n)$$

---

#### 5. Conclusion
Substituting the summation back into the total step count:
$$T(n) = 2 \\Theta(n \\log n) + 3n + 1 = \\mathbf{\\Theta(n \\log n)}$$

The running time of the given code in $\\Theta$-notation is:
$$\\mathbf{\\Theta(n \\log n)}$$"""

solutions["algo-2021-q4d"] = code_theta_solution
solutions["algo-2016-q4b"] = code_theta_solution

# -----------------------------------------------------------------------------
# 8. algo-2019-q5b
# -----------------------------------------------------------------------------
solutions["algo-2019-q5b"] = """### Solution

---

#### Part 1: Definition of Running Time of an Algorithm
The **running time** of an algorithm, denoted by $T(n)$, is the number of primitive operations (or basic computational steps) executed by the algorithm as a mathematical function of the input size $n$.

##### Why Not Measure Running Time in Physical Units (Seconds)?
Measuring running time in physical time (wall-clock seconds) is unsuitable for theoretical comparison because:
1. It depends on the specific hardware architecture (CPU clock frequency, memory bus width, cache size).
2. It depends on the software environment (operating system, compiler optimization flags, multitasking background processes).
3. It cannot be predicted for future, faster hardware or arbitrary input sizes.

Therefore, algorithm analysis defines running time abstractly:
- An idealized model of computation (such as the **Random Access Machine (RAM) model**) is assumed.
- Each basic operation (arithmetic operation, assignment, memory read/write, comparison) takes a constant amount of time $\\mathcal{O}(1)$.
- $T(n)$ counts the total number of such basic operations executed.

##### Cases of Running Time:
- **Worst-Case Running Time ($T_{\\max}(n)$):** The maximum number of steps executed on any valid input of size $n$. It provides an absolute upper bound guarantee.
- **Average-Case Running Time ($T_{\\text{avg}}(n)$):** The expected number of steps executed over all possible inputs of size $n$, weighted by their probability of occurrence.
- **Best-Case Running Time ($T_{\\min}(n)$):** The minimum number of steps executed on any input of size $n$.

---

#### Part 2: Discussion of Common Running Time Functions
In algorithm design and complexity theory, running times typically fall into standard mathematical complexity classes:

```
Fastest (Most Efficient)
   ^
   |  O(1)            Constant Time
   |  O(log log n)    Double Logarithmic Time
   |  O(log n)        Logarithmic Time
   |  O(sqrt(n))      Square Root / Sublinear Time
   |  O(n)            Linear Time
   |  O(n log n)      Linearithmic / Quasilinear Time
   |  O(n^2)          Quadratic Time
   |  O(n^3)          Cubic Time
   |  O(n^k)          Polynomial Time
   |  O(2^n)          Exponential Time
   |  O(n!)           Factorial Time
   v
Slowest (Intractable for large n)
```

##### 1. Constant Time — $\\Theta(1)$
- **Description:** The number of steps is fixed and independent of the input size $n$.
- **Growth:** Flat line; doubling $n$ causes $0\\%$ increase in running time.
- **Examples:** Accessing an array element $A[i]$, push/pop operations on a stack, evaluating an arithmetic expression $x + y$.

##### 2. Logarithmic Time — $\\Theta(\\log n)$
- **Description:** The algorithm repeatedly reduces the problem size by a constant fraction (typically halved) at each step.
- **Growth:** Extremely slow growth; when $n = 1,000,000$, $\\log_2 n \\approx 20$.
- **Examples:** Binary Search in a sorted array, search/insert in balanced Binary Search Trees (AVL, Red-Black Trees).

##### 3. Square Root / Sublinear Time — $\\Theta(\\sqrt{n})$
- **Description:** Grows proportional to the square root of $n$.
- **Growth:** Sublinear; much slower than $O(n)$, but faster than $O(\\log n)$.
- **Examples:** Primality testing by trial division up to $\\sqrt{n}$, Jump Search, $\\sqrt{n}$-decomposition.

##### 4. Linear Time — $\\Theta(n)$
- **Description:** The running time is directly proportional to the input size $n$. Doubling $n$ doubles the execution time.
- **Growth:** Steady linear line. Typically processes every input element a constant number of times.
- **Examples:** Linear search, finding the minimum/maximum element in an unsorted array, counting elements.

##### 5. Linearithmic / Quasilinear Time — $\\Theta(n \\log n)$
- **Description:** Combines linear scanning with logarithmic partitioning. Typical of optimal divide-and-conquer sorting.
- **Growth:** Slightly faster than linear; for $n = 10^6$, $n \\log_2 n \\approx 2 \\times 10^7$.
- **Examples:** Merge Sort, Heap Sort, Quick Sort (best and average cases).

##### 6. Quadratic Time — $\\Theta(n^2)$
- **Description:** Arises from nested loops where both outer and inner loops iterate up to $n$.
- **Growth:** Doubling $n$ quadruples ($4\\times$) the running time. Impractical for $n > 10^5$.
- **Examples:** Bubble Sort, Insertion Sort, Selection Sort, checking all pairs of vertices.

##### 7. Cubic Time — $\\Theta(n^3)$
- **Description:** Arises from three nested loops.
- **Growth:** Doubling $n$ increases running time by $8\\times$.
- **Examples:** Naive Matrix Multiplication, Floyd-Warshall all-pairs shortest paths algorithm.

##### 8. Polynomial Time — $\\Theta(n^k)$ (for constant $k$)
- **Description:** Any algorithm with running time bounded by a polynomial in $n$. Problems with polynomial-time solutions are classified as **tractable** (Class $\\mathbf{P}$).

##### 9. Exponential Time — $\\Theta(2^n)$ or $\\Theta(c^n)$ ($c > 1$)
- **Description:** Running time doubles with each additional element added to the input ($n \\to n+1$).
- **Growth:** Explodes rapidly; intractable for $n > 50$.
- **Examples:** Generating all subsets (power set), brute-force 0/1 Knapsack, brute-force Traveling Salesperson Problem (TSP).

##### 10. Factorial Time — $\\Theta(n!)$
- **Description:** The slowest standard complexity function. Arises from evaluating all permutations.
- **Growth:** $20! \\approx 2.43 \\times 10^{18}$ steps. Intractable for $n > 20$.
- **Examples:** Generating all permutations of a set, exhaustive search for TSP.

---

#### Numerical Comparison of Running Time Functions
Assuming a processor executing $10^9$ operations per second ($1 \\text{ GHz}$):

| Function | $n = 10$ | $n = 50$ | $n = 100$ | $n = 10^4$ | $n = 10^6$ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **$\\log_2 n$** | $3.3 \\text{ ns}$ | $5.6 \\text{ ns}$ | $6.6 \\text{ ns}$ | $13.3 \\text{ ns}$ | $20 \\text{ ns}$ |
| **$\\sqrt{n}$** | $3.16 \\text{ ns}$ | $7.07 \\text{ ns}$ | $10 \\text{ ns}$ | $100 \\text{ ns}$ | $1 \\,\\mu\\text{s}$ |
| **$n$** | $10 \\text{ ns}$ | $50 \\text{ ns}$ | $100 \\text{ ns}$ | $10 \\,\\mu\\text{s}$ | $1 \\text{ ms}$ |
| **$n \\log_2 n$** | $33 \\text{ ns}$ | $282 \\text{ ns}$ | $664 \\text{ ns}$ | $133 \\,\\mu\\text{s}$ | $20 \\text{ ms}$ |
| **$n^2$** | $100 \\text{ ns}$ | $2.5 \\,\\mu\\text{s}$ | $10 \\,\\mu\\text{s}$ | $100 \\text{ ms}$ | $16.7 \\text{ minutes}$ |
| **$n^3$** | $1 \\,\\mu\\text{s}$ | $125 \\,\\mu\\text{s}$ | $1 \\text{ ms}$ | $16.7 \\text{ minutes}$ | $31.7 \\text{ years}$ |
| **$2^n$** | $1 \\,\\mu\\text{s}$ | $13 \\text{ days}$ | $4 \\times 10^{13} \\text{ years}$ | $\\infty$ | $\\infty$ |
| **$n!$** | $3.6 \\text{ ms}$ | $9.6 \\times 10^{47} \\text{ yr}$ | $\\infty$ | $\\infty$ | $\\infty$ |"""

# -----------------------------------------------------------------------------
# 9. algo-2019-q5c
# -----------------------------------------------------------------------------
solutions["algo-2019-q5c"] = """### Solution

---

#### Segment (i) Analysis
```c
for(i=0; i<n; i++)
{
    for(j=0; j<n; j=j*2)
    { stmnt; }
}
```

##### 1. Literal Execution Analysis (As Written in Exam)
- **Outer Loop:** Iterates with $i = 0, 1, 2, \\dots, n-1$. It executes $n$ times (assuming $n > 0$).
- **Inner Loop:**
  - Initialization: $j = 0$.
  - Loop condition test: $j < n$. For any $n > 0$, $0 < n$ is `true`.
  - Body executes: `stmnt;`.
  - Update expression: `j = j * 2`.
  - Note the update:
    $$j_{\\text{new}} = 0 \\times 2 = 0$$
  - The value of $j$ remains **$0$ permanently**!
  - Consequently, for any $n > 0$, the condition $j < n$ ($0 < n$) **never becomes false**.
- **Result:**
  - For $n > 0$: The inner loop is an **infinite loop**. The statement `stmnt;` executes **infinitely many times** (Frequency = $\\mathbf{\\infty}$, non-terminating).
  - For $n \\le 0$: The outer condition $i < n$ ($0 < n$) is immediately `false`, so `stmnt;` executes **$0$ times**.

##### 2. Analysis of the Intended Exam Question Variant (`j = 1`)
In academic exam settings, this question frequently contains a typographical error where $j$ was intended to start at $1$: `for(j=1; j<n; j=j*2)`.
Let us analyze this intended correction:
- In the inner loop, $j$ starts at $1$ and doubles in each step:
  $$j = 1, 2, 4, 8, \\dots, 2^k < n$$
- The inner loop terminates when $2^k \\ge n \\implies k = \\lceil \\log_2 n \\rceil$.
- Thus, the inner loop executes $\\lceil \\log_2 n \\rceil$ times for each outer loop iteration.
- The outer loop runs $n$ times ($i = 0, 1, \\dots, n-1$).
- **Frequency of `stmnt` for intended variant:**
  $$\\text{Frequency} = n \\times \\lceil \\log_2 n \\rceil = \\mathbf{\\Theta(n \\log n)}$$

##### Summary for Segment (i):
- **Literal Code (as written):** **Infinite loop** for $n > 0$; frequency is **$\\infty$**.
- **Intended Correction ($j=1$):** **$\\mathbf{n \\lceil \\log_2 n \\rceil = \\Theta(n \\log n)}$**.

---

#### Segment (ii) Analysis
```c
p = 0;
for(i=1; i<n; i=i*2)
    { p++; }
for(j=1; j<p; j=j*2)
    { stmnt; }
```

##### 1. First Loop Analysis
- Initial state: $p = 0$.
- In the loop `for(i=1; i<n; i=i*2)`:
  - $i$ takes successive values: $1, 2, 4, 8, \\dots, 2^k$.
  - The condition $i < n$ holds as long as $2^k < n \\implies k < \\log_2 n$.
  - The loop iterates for $k = 0, 1, 2, \\dots, \\lfloor \\log_2(n-1) \\rfloor$.
  - Therefore, the number of increments to $p$ is:
    $$p = \\lceil \\log_2 n \\rceil \\quad (\\text{for } n \\ge 2; \\; p = 0 \\text{ for } n \\le 1)$$

##### 2. Second Loop Analysis
- The second loop is: `for(j=1; j<p; j=j*2) { stmnt; }`
- Here, $j$ starts at $1$ and doubles in each iteration:
  $$j = 1, 2, 4, 8, \\dots, 2^m < p$$
- The condition $j < p$ holds as long as $2^m < p \\implies m < \\log_2 p$.
- The number of times `stmnt` is executed is:
  $$\\text{Count} = \\lceil \\log_2 p \\rceil$$
- Substituting the value of $p = \\lceil \\log_2 n \\rceil$:
  $$\\text{Frequency of stmnt} = \\lceil \\log_2(\\lceil \\log_2 n \\rceil) \\rceil = \\mathbf{\\Theta(\\log \\log n)}$$

##### 3. Step Count and Time Frequency Breakdown for Segment (ii)

| Line / Statement | Frequency (Executions) | Asymptotic Order |
| :--- | :--- | :--- |
| `p = 0;` | $1$ | $\\Theta(1)$ |
| `i = 1;` | $1$ | $\\Theta(1)$ |
| `i < n` (first loop test) | $\\lceil \\log_2 n \\rceil + 1$ | $\\Theta(\\log n)$ |
| `p++;` | $\\lceil \\log_2 n \\rceil$ | $\\Theta(\\log n)$ |
| `i = i * 2;` | $\\lceil \\log_2 n \\rceil$ | $\\Theta(\\log n)$ |
| `j = 1;` | $1$ | $\\Theta(1)$ |
| `j < p` (second loop test) | $\\lceil \\log_2 p \\rceil + 1 = \\lceil \\log_2(\\lceil \\log_2 n \\rceil) \\rceil + 1$ | $\\Theta(\\log \\log n)$ |
| `stmnt;` | $\\mathbf{\\lceil \\log_2(\\lceil \\log_2 n \\rceil) \\rceil}$ | $\\mathbf{\\Theta(\\log \\log n)}$ |
| `j = j * 2;` | $\\lceil \\log_2(\\lceil \\log_2 n \\rceil) \\rceil$ | $\\Theta(\\log \\log n)$ |

**Total Time Complexity of Segment (ii):** $\\Theta(\\log n) + \\Theta(\\log \\log n) = \\mathbf{\\Theta(\\log n)}$
**Time Frequency of `stmnt`:** $\\mathbf{\\Theta(\\log \\log n)}$

---

#### Segment (iii) Analysis
```c
i = 1; k = 1;
while (k < n) {
    stmnt;
    k = k + i;
    i++;
}
```

##### 1. Tracing the Loop Variables
Let $m$ denote the number of completed iterations of the while loop. We trace $i$ and $k$:

| Iteration ($m$) | Value of $i$ before update | Value of $k$ before update | Value of $k$ after update ($k + i$) | Value of $i$ after update ($i+1$) |
| :---: | :---: | :---: | :---: | :---: |
| **0 (Initial)** | - | - | $k_0 = 1$ | $i_0 = 1$ |
| **1** | $1$ | $1$ | $k_1 = 1 + 1 = 2$ | $i_1 = 2$ |
| **2** | $2$ | $2$ | $k_2 = 2 + 2 = 4$ | $i_2 = 3$ |
| **3** | $3$ | $4$ | $k_3 = 4 + 3 = 7$ | $i_3 = 4$ |
| **4** | $4$ | $7$ | $k_4 = 7 + 4 = 11$ | $i_4 = 5$ |
| **$m$** | $m$ | $k_{m-1}$ | $k_m = 1 + \\sum_{r=1}^m r$ | $i_m = m + 1$ |

##### 2. Mathematical Expression for $k_m$
After $m$ iterations:
$$k_m = 1 + (1 + 2 + 3 + \\dots + m) = 1 + \\frac{m(m + 1)}{2} = \\frac{m^2 + m + 2}{2}$$

##### 3. Deriving the Number of Iterations $m$
The while loop continues as long as the condition $k < n$ is satisfied:
$$k_m < n \\iff \\frac{m^2 + m + 2}{2} < n \\iff m^2 + m + 2 < 2n$$
The loop terminates at the smallest integer $m$ such that:
$$m^2 + m + 2 \\ge 2n \\iff m^2 + m + (2 - 2n) \\ge 0$$

Solving the corresponding quadratic equation $m^2 + m + (2 - 2n) = 0$ using the quadratic formula:
$$m = \\frac{-1 + \\sqrt{1^2 - 4(1)(2 - 2n)}}{2} = \\frac{-1 + \\sqrt{1 - 8 + 8n}}{2} = \\frac{-1 + \\sqrt{8n - 7}}{2}$$

For large $n$:
$$\\sqrt{8n - 7} \\approx \\sqrt{8n} = 2\\sqrt{2}\\sqrt{n}$$
$$m \\approx \\frac{2\\sqrt{2}\\sqrt{n} - 1}{2} = \\sqrt{2n} - 0.5 = \\mathbf{\\Theta(\\sqrt{n})}$$

##### 4. Step Count and Time Frequency Breakdown for Segment (iii)

| Statement | Frequency (Executions) | Exact Expression | Asymptotic Order |
| :--- | :---: | :--- | :---: |
| `i = 1;` | 1 | $1$ | $\\Theta(1)$ |
| `k = 1;` | 1 | $1$ | $\\Theta(1)$ |
| `while (k < n)` | $m + 1$ | $\\lceil \\frac{\\sqrt{8n-7}-1}{2} \\rceil + 1$ | $\\Theta(\\sqrt{n})$ |
| `stmnt;` | $m$ | $\\mathbf{\\lceil \\frac{\\sqrt{8n-7}-1}{2} \\rceil}$ | $\\mathbf{\\Theta(\\sqrt{n})}$ |
| `k = k + i;` | $m$ | $\\lceil \\frac{\\sqrt{8n-7}-1}{2} \\rceil$ | $\\Theta(\\sqrt{n})$ |
| `i++;` | $m$ | $\\lceil \\frac{\\sqrt{8n-7}-1}{2} \\rceil$ | $\\Theta(\\sqrt{n})$ |

**Time Frequency of `stmnt` in Segment (iii):**
$$\\mathbf{\\text{Frequency} = \\Theta(\\sqrt{n})}$$"""

# -----------------------------------------------------------------------------
# 10. algo-2019-q8c
# -----------------------------------------------------------------------------
solutions["algo-2019-q8c"] = """### Solution

---

#### 1. Space Complexity Foundation
According to **Horowitz, Sahni, and Rajasekaran** (*Fundamentals of Computer Algorithms*), the space complexity of any program $P$ is the total amount of memory required to execute to completion, modeled as:
$$S(P) = c + S_P(I)$$
where:
- **$c$ (Fixed Space):** Space requirement independent of the input characteristics (code space, simple constants, scalar variables, and fixed-size structures).
- **$S_P(I)$ (Variable Space):** Instance-dependent space requirement, which depends on the problem instance $I$ (dynamically allocated memory, array sizes passed by value, and the **call stack space consumed by recursive invocations**).

---

#### 2. The Execution Call Stack Mechanism in Recursion
When a function calls itself recursively, the computer system uses a **Call Stack** (or **Recursion Stack**) to maintain execution context across calls.

Every time a recursive call is made:
1. A new **Activation Record (Stack Frame)** is allocated (pushed) onto the call stack.
2. The stack frame stores:
   - **Formal Parameters:** Values or reference addresses passed into the recursive call.
   - **Local Variables:** All variables declared within the scope of the function.
   - **Return Address:** The memory address in the caller code where execution must resume once the callee finishes.
   - **Dynamic Link / Frame Pointer:** Pointer to the base of the caller's stack frame.
   - **Saved CPU Register States:** Registers preserved across calls.
3. The stack frame remains allocated in memory until the base case is reached and the function returns (pops).

```
High Memory
+------------------------------------------+
| Stack Frame: Recursive Call (Depth 1)    |
| - Parameters, Local Vars, Return Address |
+------------------------------------------+
| Stack Frame: Recursive Call (Depth 2)    |
| - Parameters, Local Vars, Return Address |
+------------------------------------------+
|                   :                      |
+------------------------------------------+
| Stack Frame: Recursive Call (Depth d_max)| <-- Active Top of Stack
| - Parameters, Local Vars, Return Address |
+------------------------------------------+
Low Memory (Stack grows downward)
```

---

#### 3. The Basic Paradigm to Find Space Complexity of a Recursive Algorithm
Finding the space complexity of any recursive algorithm follows a systematic **5-Step Paradigm**:

##### Step 1: Determine the Memory per Stack Frame ($s_{\\text{frame}}$)
- Identify all formal parameters and local variables in one invocation of the recursive function.
- If all parameters and local variables are scalar types (e.g., `int`, `float`, pointers) and no local arrays are instantiated:
  $$s_{\\text{frame}} = \\mathcal{O}(1) \\quad (\\text{constant space per call})$$
- If a recursive function instantiates a local array of size $m$ within each frame:
  $$s_{\\text{frame}} = \\mathcal{O}(m)$$

##### Step 2: Determine the Maximum Recursion Depth ($d_{\\max}(n)$)
- Draw or analyze the **Recursion Tree**.
- The maximum recursion depth $d_{\\max}(n)$ is the length of the **longest path from the root to a leaf** in the recursion tree.
- Note a crucial principle: **At any instant in time, only the active call chain along the current path from the root to the currently executing node exists on the stack.** Subproblems that have already returned have their stack frames deallocated (popped)!
  - For linear recursion ($n \\to n - 1$): $d_{\\max}(n) = n$.
  - For balanced divide-and-conquer ($n \\to n/2$): $d_{\\max}(n) = \\lceil \\log_2 n \\rceil$.
  - For unbalanced divide-and-conquer (e.g., Quick Sort worst-case): $d_{\\max}(n) = n$.

##### Step 3: Compute the Total Call Stack Space ($S_{\\text{stack}}(n)$)
Sum the stack frame sizes along the deepest active call chain:
$$S_{\\text{stack}}(n) = \\sum_{k=1}^{d_{\\max}(n)} s_{\\text{frame}}(k)$$
When each stack frame consumes constant space $c_f$:
$$S_{\\text{stack}}(n) = d_{\\max}(n) \\times c_f = \\mathbf{\\mathcal{O}(d_{\\max}(n))}$$

##### Step 4: Account for Auxiliary Heap Memory ($S_{\\text{heap}}(n)$)
- Check whether the algorithm dynamically allocates memory on the heap (using `malloc`, `new`, or auxiliary global/shared arrays) during execution.
- If memory is allocated dynamically and persists across calls (e.g., the auxiliary merge buffer in Merge Sort), include it.

##### Step 5: Formulate Total Space Complexity
$$S_{\\text{total}}(n) = S_{\\text{fixed}} + S_{\\text{stack}}(n) + S_{\\text{heap}}(n)$$
In asymptotic notation:
$$S(n) = \\mathcal{O}(d_{\\max}(n) + S_{\\text{heap}}(n))$$

---

#### 4. Illustrative Examples Applying the Paradigm

##### Example 1: Recursive Factorial
```text
Algorithm Factorial(n):
    if n <= 1 then return 1;
    return n * Factorial(n - 1);
```
1. Frame size: Scalar parameter `n`, return address $\\implies s_{\\text{frame}} = \\mathcal{O}(1)$.
2. Recursion depth: Calls chain down $n, n-1, \\dots, 1 \\implies d_{\\max}(n) = n$.
3. Stack space: $n \\times \\mathcal{O}(1) = \\mathcal{O}(n)$.
4. Dynamic heap space: $0$.
5. **Total Space Complexity:** $\\mathbf{\\mathcal{O}(n)}$.

##### Example 2: Naive Recursive Fibonacci
```text
Algorithm Fib(n):
    if n <= 1 then return n;
    return Fib(n - 1) + Fib(n - 2);
```
1. Frame size: $\\mathcal{O}(1)$.
2. Recursion Tree: Although the tree has $\\Theta(2^n)$ total nodes, execution is depth-first (DFS). The maximum number of frames on the stack at any one time is the height of the tree:
   $$d_{\\max}(n) = n$$
3. Stack space: $n \\times \\mathcal{O}(1) = \\mathcal{O}(n)$.
4. **Total Space Complexity:** $\\mathbf{\\mathcal{O}(n)}$ *(NOT $\\mathcal{O}(2^n)$)*.

##### Example 3: Merge Sort
```text
Algorithm MergeSort(A, low, high):
    if low < high then
        mid = (low + high) / 2
        MergeSort(A, low, mid)
        MergeSort(A, mid + 1, high)
        Merge(A, low, mid, high)
```
1. Frame size: Pointers/indices `low`, `high`, `mid`, return address $\\implies s_{\\text{frame}} = \\mathcal{O}(1)$.
2. Recursion depth: The array is halved at each level $\\implies d_{\\max}(n) = \\lceil \\log_2 n \\rceil$.
3. Stack space: $\\mathcal{O}(\\log n)$.
4. Auxiliary Heap Memory: The `Merge` procedure requires an auxiliary array of size $n$ to merge sorted halves $\\implies S_{\\text{heap}}(n) = \\mathcal{O}(n)$.
5. **Total Space Complexity:**
   $$S(n) = \\mathcal{O}(\\log n) + \\mathcal{O}(n) = \\mathbf{\\mathcal{O}(n)}$$

---

#### 5. Optimization: Tail Call Optimization (TCO)
When a recursive call is the very last operation in a function (tail recursion), modern optimizing compilers can reuse the existing stack frame instead of pushing a new one:
$$\\text{Tail Recursion Stack Space: } \\mathcal{O}(n) \\xrightarrow{\\text{TCO}} \\mathbf{\\mathcal{O}(1)}$$"""

# -----------------------------------------------------------------------------
# 11. algo-2018-q1b
# -----------------------------------------------------------------------------
solutions["algo-2018-q1b"] = """### Solution

---

#### 1. Given Code Segment
```c
int **matrix_sum(int m1[][3], int m2[][3]) {
    int i, j, **m3;
    m3 = malloc(sizeof(int*) * 3);
    for(i = 0; i < 3; i++)
    {
        for(j = 0; j < 3; j++)
            m3[i][j] = m1[i][j] + m2[i][j];
    }
    return m3;
}
```

---

#### 2. Space Complexity and Memory Step Count
We are given:
$$\\text{sizeof(int)} = 2 \\text{ bytes}$$

In standard computer architecture with 16-bit word size (where `sizeof(int) = 2 bytes`), address pointers are typically **$2$ bytes** (`sizeof(pointer) = 2 bytes`). On a 32-bit architecture, pointers are **$4$ bytes**. We provide the exact calculations for both conventions.

##### A. Breakdown of Space Requirements:
According to Horowitz & Sahni:
$$S(P) = c + S_P(I)$$

1. **Fixed Space Requirements ($c$ — Stack Frame):**
   - **Formal Parameters:**
     - In C, a 2D array parameter declared as `int m1[][3]` decays into a pointer to an array of 3 integers: `int (*m1)[3]`.
     - Size of `m1`: 1 pointer = $2 \\text{ bytes}$ (or $4 \\text{ bytes}$ on 32-bit).
     - Size of `m2`: 1 pointer = $2 \\text{ bytes}$ (or $4 \\text{ bytes}$ on 32-bit).
     *(Note: If considered as matrices passed by value, each $3 \\times 3$ matrix would take $3 \\times 3 \\times 2 = 18 \\text{ bytes}$; but in C syntax, arrays are passed by reference/pointer).*
   - **Local Variables:**
     - `int i`: $2 \\text{ bytes}$.
     - `int j`: $2 \\text{ bytes}$.
     - `int **m3`: pointer-to-pointer variable = $2 \\text{ bytes}$ (or $4 \\text{ bytes}$ on 32-bit).
   - **Activation Record Overhead:**
     - Return address: $2 \\text{ bytes}$ (or $4 \\text{ bytes}$).
     - Saved frame pointer: $2 \\text{ bytes}$ (or $4 \\text{ bytes}$).

2. **Variable / Dynamic Memory Space ($S_P(I)$ — Heap):**
   - The statement `m3 = malloc(sizeof(int*) * 3);` dynamically allocates an array of $3$ pointers to `int` on the heap:
     $$\\text{Allocated Heap Memory} = 3 \\times \\text{sizeof(int*)}$$
     - If pointer size is $2 \\text{ bytes}$: $3 \\times 2 = \\mathbf{6 \\text{ bytes}}$.
     - If pointer size is $4 \\text{ bytes}$: $3 \\times 4 = \\mathbf{12 \\text{ bytes}}$.
   - *(Note on code logic: In complete C code, each row `m3[i]` should also be allocated via `malloc(sizeof(int) * 3)` for $3 \\times 3 \\times 2 = 18 \\text{ bytes}$. As written in the snippet, only the top-level pointer array is allocated).*

##### Memory Summary Table:

| Memory Component | Category | Quantity | Size (16-bit Pointers) | Size (32-bit Pointers) |
| :--- | :--- | :---: | :---: | :---: |
| Parameter `m1[][3]` | Fixed (Stack) | 1 pointer | 2 bytes | 4 bytes |
| Parameter `m2[][3]` | Fixed (Stack) | 1 pointer | 2 bytes | 4 bytes |
| Local variable `i` | Fixed (Stack) | 1 integer | 2 bytes | 2 bytes |
| Local variable `j` | Fixed (Stack) | 1 integer | 2 bytes | 2 bytes |
| Local pointer `**m3` | Fixed (Stack) | 1 pointer | 2 bytes | 4 bytes |
| Return address & Frame pointer | Fixed (Stack) | Overhead | 4 bytes | 8 bytes |
| Dynamic array `malloc(sizeof(int*)*3)` | Variable (Heap) | 3 pointers | 6 bytes | 12 bytes |
| **Total Memory Required** | | | **20 bytes** | **36 bytes** |

---

#### 3. Time Step Count Analysis (Tabular Method)
We determine the exact step counts of the program using the **Tabular Method**:
- $s/e$: Steps per execution.
- **Frequency**: Number of times the statement executes.
- **Total Steps**: $s/e \\times \\text{Frequency}$.

| Line | Statement | $s/e$ | Frequency (Count) | Total Steps ($s/e \\times \\text{Frequency}$) |
| :---: | :--- | :---: | :---: | :---: |
| 1 | `int **matrix_sum(int m1[][3], int m2[][3]) {` | 0 | 1 | 0 |
| 2 | `    int i, j, **m3;` | 0 | 1 | 0 |
| 3 | `    m3 = malloc(sizeof(int*) * 3);` | 1 | 1 | 1 |
| 4 | `    for(i = 0; i < 3; i++)` | 1 | $3 + 1 = 4$ | 4 |
| 5 | `    {` | 0 | 0 | 0 |
| 6 | `        for(j = 0; j < 3; j++)` | 1 | $3 \\times (3 + 1) = 12$ | 12 |
| 7 | `            m3[i][j] = m1[i][j] + m2[i][j];` | 1 | $3 \\times 3 = 9$ | 9 |
| 8 | `    }` | 0 | 0 | 0 |
| 9 | `    return m3;` | 1 | 1 | 1 |
| 10 | `}` | 0 | 0 | 0 |
| | **Total Step Count** | | | **27 steps** |

##### Detailed Frequency Justification:
- **Line 4 (`for(i = 0; i < 3; i++)`):**
  - Loop index $i$ takes values $0, 1, 2$ (3 iterations).
  - The loop condition test $i < 3$ is evaluated $3 + 1 = 4$ times (failing on $i = 3$).
  - Total = **4 steps**.
- **Line 6 (`for(j = 0; j < 3; j++)`):**
  - For each of the $3$ iterations of the outer loop, the inner loop header executes $3 + 1 = 4$ times.
  - Total frequency = $3 \\times 4 = \\mathbf{12 \\text{ steps}}$.
- **Line 7 (`m3[i][j] = m1[i][j] + m2[i][j];`):**
  - Executed inside both loops: $3 \\times 3 = \\mathbf{9 \\text{ times}}$.
  - Total = **9 steps**.
- **Line 3 (`malloc`):** Executed once = **1 step**.
- **Line 9 (`return m3`):** Executed once = **1 step**.

##### Sum of Step Counts:
$$\\text{Total Steps} = 1 + 4 + 12 + 9 + 1 = \\mathbf{27 \\text{ steps}}$$

---

#### 4. Total Execution Time with Respect to Unit of Time ($m \\text{ sec}$)
The problem states: *\"where the unit of time is m sec (milliseconds)\"*.

Let $t_{\\text{step}}$ denote the time taken per step:
$$t_{\\text{step}} = C \\text{ ms (milliseconds per step)}$$

If each step executes in 1 unit of time ($1 \\text{ ms}$):
$$\\text{Total Time} = 27 \\times 1 \\text{ ms} = \\mathbf{27 \\text{ ms}}$$

More generally, if each step takes $C \\text{ ms}$:
$$\\text{Total Time } T = 27 \\times C \\text{ ms}$$

##### Generalization for an $n \\times n$ Matrix:
For arbitrary matrix dimension $n$:
$$T(n) = 1 + (n + 1) + n(n + 1) + n^2 + 1 = 2n^2 + 2n + 3 \\text{ steps}$$
Asymptotically:
$$T(n) = \\mathbf{\\Theta(n^2)}$$"""

print(f"Total solutions drafted: {len(solutions)}")
os.makedirs("data/solutions/algo", exist_ok=True)

output_data = {
    "topic_id": 3,
    "keyword": "#AnalysisOfAlgorithms",
    "solutions": solutions
}

with open("data/solutions/algo/topic_03.json", "w", encoding="utf-8") as f:
    json.dump(output_data, f, indent=2, ensure_ascii=False)

print("Saved data/solutions/algo/topic_03.json successfully!")
