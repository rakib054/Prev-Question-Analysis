import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_FILE = ROOT / "data" / "solutions" / "algo" / "topic_06.json"

solutions = {}

# ==============================================================================
# Question 1: algo-2024-q3b
# ==============================================================================
solutions["algo-2024-q3b"] = r"""### Solution

---

#### 1. Problem Formulation & Congruence System
We are given the following system of linear congruences representing timestamp constraints:
$$\begin{aligned}
x &\equiv 2 \pmod 5 \\
x &\equiv 3 \pmod 7 \\
x &\equiv 4 \pmod 9
\end{aligned}$$
Here:
- Remainders: $a_1 = 2$, $a_2 = 3$, $a_3 = 4$.
- Moduli: $m_1 = 5$, $m_2 = 7$, $m_3 = 9$.

##### Pairwise Coprimality Check:
$$\gcd(m_1, m_2) = \gcd(5, 7) = 1$$
$$\gcd(m_1, m_3) = \gcd(5, 9) = 1$$
$$\gcd(m_2, m_3) = \gcd(7, 9) = 1$$
Since all moduli are pairwise coprime ($\gcd(m_i, m_j) = 1$ for all $i \ne j$), the **Chinese Remainder Theorem (CRT)** guarantees that a unique solution exists modulo the product of the moduli.

---

#### 2. Computation of Total and Partial Moduli
Compute the product of all moduli:
$$M = m_1 \cdot m_2 \cdot m_3 = 5 \times 7 \times 9 = 315$$

Compute the partial moduli $M_i = \frac{M}{m_i}$:
- $M_1 = \frac{M}{m_1} = \frac{315}{5} = 63$
- $M_2 = \frac{M}{m_2} = \frac{315}{7} = 45$
- $M_3 = \frac{M}{m_3} = \frac{315}{9} = 35$

---

#### 3. Finding Modular Multiplicative Inverses via Extended Euclidean Algorithm
For each $i \in \{1, 2, 3\}$, we determine the modular inverse $y_i$ such that:
$$M_i \cdot y_i \equiv 1 \pmod{m_i}$$

##### Step 3.1: Finding $y_1$ such that $63 y_1 \equiv 1 \pmod 5$
Reducing $63 \pmod 5$:
$$63 \equiv 3 \pmod 5 \implies 3 y_1 \equiv 1 \pmod 5$$

Apply the **Extended Euclidean Algorithm** to $a = 63$ and $b = 5$:
- Division steps ($a = q \cdot b + r$):
  $$\begin{aligned}
  63 &= 12 \times 5 + 3 \\
  5 &= 1 \times 3 + 2 \\
  3 &= 1 \times 2 + 1 \\
  2 &= 2 \times 1 + 0
  \end{aligned}$$
- Back-substitution to express $\gcd(63, 5) = 1$ as a Bézout linear combination:
  $$\begin{aligned}
  1 &= 3 - 1 \times 2 \\
  &= 3 - 1 \times (5 - 1 \times 3) = 2 \times 3 - 1 \times 5 \\
  &= 2 \times (63 - 12 \times 5) - 1 \times 5 \\
  &= 2 \times 63 - 25 \times 5
  \end{aligned}$$
- Taking this relation modulo $5$:
  $$2 \times 63 \equiv 1 \pmod 5 \implies y_1 = 2$$
- Verification: $63 \times 2 = 126 = 25 \times 5 + 1 \equiv 1 \pmod 5$.

##### Step 3.2: Finding $y_2$ such that $45 y_2 \equiv 1 \pmod 7$
Reducing $45 \pmod 7$:
$$45 \equiv 3 \pmod 7 \implies 3 y_2 \equiv 1 \pmod 7$$

Apply the **Extended Euclidean Algorithm** to $a = 45$ and $b = 7$:
- Division steps:
  $$\begin{aligned}
  45 &= 6 \times 7 + 3 \\
  7 &= 2 \times 3 + 1 \\
  3 &= 3 \times 1 + 0
  \end{aligned}$$
- Back-substitution:
  $$\begin{aligned}
  1 &= 7 - 2 \times 3 \\
  &= 7 - 2 \times (45 - 6 \times 7) \\
  &= 13 \times 7 - 2 \times 45
  \end{aligned}$$
- Taking this relation modulo $7$:
  $$-2 \times 45 \equiv 1 \pmod 7 \implies y_2 \equiv -2 \equiv 5 \pmod 7$$
  Thus, $y_2 = 5$.
- Verification: $45 \times 5 = 225 = 32 \times 7 + 1 \equiv 1 \pmod 7$.

##### Step 3.3: Finding $y_3$ such that $35 y_3 \equiv 1 \pmod 9$
Reducing $35 \pmod 9$:
$$35 \equiv 8 \equiv -1 \pmod 9 \implies 8 y_3 \equiv 1 \pmod 9$$

Apply the **Extended Euclidean Algorithm** to $a = 35$ and $b = 9$:
- Division steps:
  $$\begin{aligned}
  35 &= 3 \times 9 + 8 \\
  9 &= 1 \times 8 + 1 \\
  8 &= 8 \times 1 + 0
  \end{aligned}$$
- Back-substitution:
  $$\begin{aligned}
  1 &= 9 - 1 \times 8 \\
  &= 9 - 1 \times (35 - 3 \times 9) \\
  &= 4 \times 9 - 1 \times 35
  \end{aligned}$$
- Taking this relation modulo $9$:
  $$-1 \times 35 \equiv 1 \pmod 9 \implies y_3 \equiv -1 \equiv 8 \pmod 9$$
  Thus, $y_3 = 8$.
- Verification: $35 \times 8 = 280 = 31 \times 9 + 1 \equiv 1 \pmod 9$.

---

#### 4. Assembling the CRT Solution
Using the Chinese Remainder Theorem reconstruction formula:
$$x = \sum_{i=1}^3 a_i M_i y_i \pmod M$$

Evaluate each term:
- **Term 1**: $a_1 M_1 y_1 = 2 \times 63 \times 2 = 252$
- **Term 2**: $a_2 M_2 y_2 = 3 \times 45 \times 5 = 675$
- **Term 3**: $a_3 M_3 y_3 = 4 \times 35 \times 8 = 1120$

Summing all terms:
$$\sum_{i=1}^3 a_i M_i y_i = 252 + 675 + 1120 = 2047$$

Now reduce modulo $M = 315$:
$$2047 = 6 \times 315 + 157$$
$$x = 2047 \bmod 315 = 157$$

The general integer solution is:
$$x \equiv 157 \pmod{315} \implies x = 157 + 315k, \quad k \in \mathbb{Z}$$

For the **smallest non-negative integer**, we choose $k = 0$:
$$\mathbf{x = 157}$$

---

#### 5. Verification of the Solution
We verify that $x = 157$ satisfies all three original congruences:
1. $157 = 31 \times 5 + 2 \implies 157 \equiv 2 \pmod 5$ $\quad \checkmark$
2. $157 = 22 \times 7 + 3 \implies 157 \equiv 3 \pmod 7$ $\quad \checkmark$
3. $157 = 17 \times 9 + 4 \implies 157 \equiv 4 \pmod 9$ $\quad \checkmark$

All constraints are satisfied. Thus, the smallest non-negative integer timestamp is **$157$**."""


# ==============================================================================
# Question 2: algo-2024-q4b & Question 10: algo-2019-q7a
# ==============================================================================
sol_eval_mult = r"""### Solution

---

#### 1. Theoretical Framework: Polynomial Multiplication via Evaluation and Interpolation
In classical algebra, multiplying two polynomials $A(x)$ and $B(x)$ in coefficient form by standard convolution requires $O(n^2)$ coefficient multiplications. 
An alternative, powerful approach based on **algebraic transformation** follows a three-step paradigm:
$$\begin{array}{ccccc}
\text{Coefficient Form: } A(x), B(x) & \xrightarrow{\text{Evaluation at } d+1 \text{ points}} & \{(x_k, A(x_k))\}, \{(x_k, B(x_k))\} \\
& & \Big\downarrow \text{Pointwise Product} \\
\text{Coefficient Form: } C(x) & \xleftarrow{\text{Interpolation}} & \{(x_k, C(x_k)) = (x_k, A(x_k) \cdot B(x_k))\}
\end{array}$$

##### Degree Analysis:
- $A(x) = 3x^2 + 4x + 1 \implies \deg(A) = 2$
- $B(x) = x^2 + 2x + 5 \implies \deg(B) = 2$
- Resultant polynomial $C(x) = A(x) \times B(x)$ has degree:
  $$\deg(C) = \deg(A) + \deg(B) = 2 + 2 = 4$$
- By the **Fundamental Theorem of Algebra**, a polynomial of degree $d = 4$ is uniquely determined by at least $d + 1 = 5$ distinct evaluation points.

---

#### 2. Evaluation Step
We choose 5 convenient, symmetric integer points to minimize arithmetic complexity:
$$\{x_0, x_1, x_2, x_3, x_4\} = \{0, 1, -1, 2, -2\}$$

Now evaluate $A(x)$ and $B(x)$ at each point:

1. **At $x_0 = 0$**:
   $$\begin{aligned}
   A(0) &= 3(0)^2 + 4(0) + 1 = 1 \\
   B(0) &= (0)^2 + 2(0) + 5 = 5 \\
   C(0) &= A(0) \times B(0) = 1 \times 5 = 5
   \end{aligned}$$

2. **At $x_1 = 1$**:
   $$\begin{aligned}
   A(1) &= 3(1)^2 + 4(1) + 1 = 3 + 4 + 1 = 8 \\
   B(1) &= (1)^2 + 2(1) + 5 = 1 + 2 + 5 = 8 \\
   C(1) &= A(1) \times B(1) = 8 \times 8 = 64
   \end{aligned}$$

3. **At $x_2 = -1$**:
   $$\begin{aligned}
   A(-1) &= 3(-1)^2 + 4(-1) + 1 = 3 - 4 + 1 = 0 \\
   B(-1) &= (-1)^2 + 2(-1) + 5 = 1 - 2 + 5 = 4 \\
   C(-1) &= A(-1) \times B(-1) = 0 \times 4 = 0
   \end{aligned}$$

4. **At $x_3 = 2$**:
   $$\begin{aligned}
   A(2) &= 3(2)^2 + 4(2) + 1 = 3(4) + 8 + 1 = 21 \\
   B(2) &= (2)^2 + 2(2) + 5 = 4 + 4 + 5 = 13 \\
   C(2) &= A(2) \times B(2) = 21 \times 13 = 273
   \end{aligned}$$

5. **At $x_4 = -2$**:
   $$\begin{aligned}
   A(-2) &= 3(-2)^2 + 4(-2) + 1 = 3(4) - 8 + 1 = 5 \\
   B(-2) &= (-2)^2 + 2(-2) + 5 = 4 - 4 + 5 = 5 \\
   C(-2) &= A(-2) \times B(-2) = 5 \times 5 = 25
   \end{aligned}$$

##### Summary of Point-Value Pairs:
| Evaluation Point $x_k$ | $A(x_k)$ | $B(x_k)$ | $C(x_k) = A(x_k) \cdot B(x_k)$ |
|:---:|:---:|:---:|:---:|
| $0$ | $1$ | $5$ | **$5$** |
| $1$ | $8$ | $8$ | **$64$** |
| $-1$ | $0$ | $4$ | **$0$** |
| $2$ | $21$ | $13$ | **$273$** |
| $-2$ | $5$ | $5$ | **$25$** |

---

#### 3. Interpolation Step: Reconstructing $C(x)$
Let the polynomial in coefficient form be:
$$C(x) = c_4 x^4 + c_3 x^3 + c_2 x^2 + c_1 x + c_0$$

Setting up the Vandermonde linear system for the 5 points:
$$\begin{pmatrix}
1 & 0 & 0 & 0 & 0 \\
1 & 1 & 1 & 1 & 1 \\
1 & -1 & 1 & -1 & 1 \\
1 & 2 & 4 & 8 & 16 \\
1 & -2 & 4 & -8 & 16
\end{pmatrix}
\begin{pmatrix}
c_0 \\ c_1 \\ c_2 \\ c_3 \\ c_4
\end{pmatrix}
=
\begin{pmatrix}
5 \\ 64 \\ 0 \\ 273 \\ 25
\end{pmatrix}$$

##### Step 3.1: Determination of $c_0$
From the first equation ($x = 0$):
$$c_0 = C(0) = 5$$

##### Step 3.2: Exploiting Symmetry at $x = \pm 1$
Substitute $c_0 = 5$ into the equations for $x = 1$ and $x = -1$:
$$\begin{aligned}
C(1) = c_4 + c_3 + c_2 + c_1 + 5 = 64 &\implies c_4 + c_3 + c_2 + c_1 = 59 \quad \text{--- (1)} \\
C(-1) = c_4 - c_3 + c_2 - c_1 + 5 = 0 &\implies c_4 - c_3 + c_2 - c_1 = -5 \quad \text{--- (2)}
\end{aligned}$$

- Add $(1)$ and $(2)$ to isolate even powers:
  $$2(c_4 + c_2) = 54 \implies c_4 + c_2 = 27 \quad \text{--- (3)}$$
- Subtract $(2)$ from $(1)$ to isolate odd powers:
  $$2(c_3 + c_1) = 64 \implies c_3 + c_1 = 32 \quad \text{--- (4)}$$

##### Step 3.3: Exploiting Symmetry at $x = \pm 2$
Substitute $c_0 = 5$ into the equations for $x = 2$ and $x = -2$:
$$\begin{aligned}
C(2) = 16 c_4 + 8 c_3 + 4 c_2 + 2 c_1 + 5 = 273 &\implies 16 c_4 + 8 c_3 + 4 c_2 + 2 c_1 = 268 \\
&\implies 8 c_4 + 4 c_3 + 2 c_2 + c_1 = 134 \quad \text{--- (5)} \\
C(-2) = 16 c_4 - 8 c_3 + 4 c_2 - 2 c_1 + 5 = 25 &\implies 16 c_4 - 8 c_3 + 4 c_2 - 2 c_1 = 20 \\
&\implies 8 c_4 - 4 c_3 + 2 c_2 - c_1 = 10 \quad \text{--- (6)}
\end{aligned}$$

- Add $(5)$ and $(6)$ to isolate even powers:
  $$16 c_4 + 4 c_2 = 144 \implies 4 c_4 + c_2 = 36 \quad \text{--- (7)}$$
- Subtract $(6)$ from $(5)$ to isolate odd powers:
  $$8 c_3 + 2 c_1 = 124 \implies 4 c_3 + c_1 = 62 \quad \text{--- (8)}$$

##### Step 3.4: Solving for the Even Coefficients ($c_4, c_2$)
We have the $2 \times 2$ system from $(3)$ and $(7)$:
$$\begin{cases}
c_4 + c_2 = 27 \\
4 c_4 + c_2 = 36
\end{cases}$$
Subtract the first from the second:
$$(4 c_4 + c_2) - (c_4 + c_2) = 36 - 27 \implies 3 c_4 = 9 \implies \mathbf{c_4 = 3}$$
Substitute $c_4 = 3$ back into $(3)$:
$$3 + c_2 = 27 \implies \mathbf{c_2 = 24}$$

##### Step 3.5: Solving for the Odd Coefficients ($c_3, c_1$)
We have the $2 \times 2$ system from $(4)$ and $(8)$:
$$\begin{cases}
c_3 + c_1 = 32 \\
4 c_3 + c_1 = 62
\end{cases}$$
Subtract the first from the second:
$$(4 c_3 + c_1) - (c_3 + c_1) = 62 - 32 \implies 3 c_3 = 30 \implies \mathbf{c_3 = 10}$$
Substitute $c_3 = 10$ back into $(4)$:
$$10 + c_1 = 32 \implies \mathbf{c_1 = 22}$$

---

#### 4. Resultant Polynomial
Assembling all computed coefficients:
- $c_4 = 3$
- $c_3 = 10$
- $c_2 = 24$
- $c_1 = 22$
- $c_0 = 5$

$$\mathbf{C(x) = 3x^4 + 10x^3 + 24x^2 + 22x + 5}$$

---

#### 5. Verification via Direct Polynomial Multiplication (Convolution)
We verify the result using classical distributive multiplication:
$$\begin{aligned}
C(x) &= (3x^2 + 4x + 1)(x^2 + 2x + 5) \\
&= 3x^2(x^2 + 2x + 5) + 4x(x^2 + 2x + 5) + 1(x^2 + 2x + 5) \\
&= (3x^4 + 6x^3 + 15x^2) + (4x^3 + 8x^2 + 20x) + (x^2 + 2x + 5) \\
&= 3x^4 + (6 + 4)x^3 + (15 + 8 + 1)x^2 + (20 + 2)x + 5 \\
&= 3x^4 + 10x^3 + 24x^2 + 22x + 5
\end{aligned}$$
The algebraic transformation via evaluation and interpolation produces the identical, verified polynomial."""

solutions["algo-2024-q4b"] = sol_eval_mult
solutions["algo-2019-q7a"] = sol_eval_mult


# ==============================================================================
# Question 3: algo-2024-q4c
# ==============================================================================
solutions["algo-2024-q4c"] = r"""### Solution

---

#### 1. Given Polynomial and Evaluation Goal
We are given the 4th-degree polynomial:
$$f(x) = 5x^4 - 3x^3 + 4x^2 - 9x + 1$$
We need to evaluate $f(x)$ at $x = 2$ and compare the computational efficiency of the **Straightforward (Direct) Method** versus **Horner's Method**.

Polynomial Parameters:
- Degree: $n = 4$
- Coefficients: $a_4 = 5$, $a_3 = -3$, $a_2 = 4$, $a_1 = -9$, $a_0 = 1$
- Evaluation argument: $x = 2$

---

#### 2. Evaluation via Straightforward (Direct) Method

##### Algorithmic Principle:
The straightforward method evaluates each term $a_i x^i$ independently by computing powers of $x$ from scratch (or explicitly) and multiplying by the respective coefficient, then summing all terms:
$$f(x) = a_4 (x \cdot x \cdot x \cdot x) + a_3 (x \cdot x \cdot x) + a_2 (x \cdot x) + a_1 x + a_0$$

##### Step-by-Step Term Evaluation at $x = 2$:
1. **Term 4 ($a_4 x^4$)**:
   - Power $x^4 = 2 \times 2 \times 2 \times 2 = 16$ ($3$ multiplications).
   - Multiplication by coefficient: $5 \times 16 = 80$ ($1$ multiplication).
   - Subtotal multiplications for Term 4: $4$.
2. **Term 3 ($a_3 x^3$)**:
   - Power $x^3 = 2 \times 2 \times 2 = 8$ ($2$ multiplications).
   - Multiplication by coefficient: $-3 \times 8 = -24$ ($1$ multiplication).
   - Subtotal multiplications for Term 3: $3$.
3. **Term 2 ($a_2 x^2$)**:
   - Power $x^2 = 2 \times 2 = 4$ ($1$ multiplication).
   - Multiplication by coefficient: $4 \times 4 = 16$ ($1$ multiplication).
   - Subtotal multiplications for Term 2: $2$.
4. **Term 1 ($a_1 x$)**:
   - Power $x^1 = 2$ ($0$ multiplications).
   - Multiplication by coefficient: $-9 \times 2 = -18$ ($1$ multiplication).
   - Subtotal multiplications for Term 1: $1$.
5. **Term 0 ($a_0$)**:
   - Constant term: $1$ ($0$ multiplications).

##### Summation (Additions):
Sum the computed values left to right:
$$\begin{aligned}
\text{Step 1: } & 80 + (-24) = 56 \\
\text{Step 2: } & 56 + 16 = 72 \\
\text{Step 3: } & 72 + (-18) = 54 \\
\text{Step 4: } & 54 + 1 = 55
\end{aligned}$$
Thus, $f(2) = 55$.

##### Operation Count for Straightforward Method:
- **Multiplications**:
  $$\sum_{i=1}^n i = 4 + 3 + 2 + 1 = \frac{n(n+1)}{2} = \frac{4 \times 5}{2} = 10 \text{ multiplications}$$
  *(Note: Even if powers of $x$ are saved incrementally, it requires $n-1 = 3$ power multiplications plus $n = 4$ coefficient multiplications, totaling $7$ multiplications).*
- **Additions / Subtractions**:
  $$n = 4 \text{ additions}$$
- **Total Operations**:
  $$10 + 4 = 14 \text{ operations}$$

---

#### 3. Evaluation via Horner's Method (Synthetic Division)

##### Algorithmic Principle:
Horner's rule factors the polynomial into an optimal nested parenthesization using the distributive law:
$$f(x) = (((a_4 x + a_3)x + a_2)x + a_1)x + a_0$$
Substituting the given coefficients:
$$f(x) = (((5x - 3)x + 4)x - 9)x + 1$$

The algorithm starts from the highest-degree coefficient and iteratively computes:
$$\begin{aligned}
p_n &= a_n \\
p_{i-1} &= p_i \cdot x + a_{i-1} \quad \text{for } i = n, n-1, \dots, 1 \\
f(x) &= p_0
\end{aligned}$$

##### Step-by-Step Recurrence at $x = 2$:
1. $p_4 = a_4 = 5$
2. $p_3 = p_4 \cdot (2) + a_3 = 5 \times 2 + (-3) = 10 - 3 = 7$ $\quad (1 \text{ mult}, 1 \text{ add})$
3. $p_2 = p_3 \cdot (2) + a_2 = 7 \times 2 + 4 = 14 + 4 = 18$ $\quad (1 \text{ mult}, 1 \text{ add})$
4. $p_1 = p_2 \cdot (2) + a_1 = 18 \times 2 + (-9) = 36 - 9 = 27$ $\quad (1 \text{ mult}, 1 \text{ add})$
5. $p_0 = p_1 \cdot (2) + a_0 = 27 \times 2 + 1 = 54 + 1 = 55$ $\quad (1 \text{ mult}, 1 \text{ add})$

Hence, $f(2) = p_0 = 55$.

##### Synthetic Division Tableau:
```
  x = 2 |    5     -3      4     -9      1
        |          10     14     36     54
        -----------------------------------
             5      7     18     27   | 55
```
- **Quotient Polynomial**: $Q(x) = 5x^3 + 7x^2 + 18x + 27$
- **Remainder**: $R = 55 = f(2)$
- Polynomial identity: $f(x) = (x - 2)(5x^3 + 7x^2 + 18x + 27) + 55$.

##### Operation Count for Horner's Method:
- **Multiplications**: $n = 4 \text{ multiplications}$
- **Additions / Subtractions**: $n = 4 \text{ additions}$
- **Total Operations**: $n + n = 2n = 8 \text{ operations}$

---

#### 4. Detailed Efficiency Comparison

| Metric / Dimension | Straightforward Method (Naïve) | Horner's Method | Performance Improvement |
|:---|:---:|:---:|:---:|
| **Multiplications ($n=4$)** | $\frac{n(n+1)}{2} = 10$ | $n = 4$ | **$60\%$ reduction** (6 fewer multiplications) |
| **Additions ($n=4$)** | $n = 4$ | $n = 4$ | Equal ($0\%$ difference) |
| **Total Operations ($n=4$)** | $\frac{n^2 + 3n}{2} = 14$ | $2n = 8$ | **$42.86\%$ reduction** (6 fewer operations) |
| **General Time Complexity** | $O(n^2)$ | $\Theta(n)$ | Quadratic $\to$ Strictly Linear |
| **Auxiliary Storage** | $O(n)$ or $O(1)$ | $O(1)$ (single accumulator) | Constant registers |
| **Numerical Stability** | Prone to catastrophic cancellation and power overflow | Numerically stable; minimizes rounding error propagation | Superior condition number |
| **Bonus Output** | Evaluated value only | Yields deflated quotient $Q(x)$ for root-finding | Enables synthetic deflation |

##### Conclusion:
For $f(x) = 5x^4 - 3x^3 + 4x^2 - 9x + 1$ at $x = 2$, Horner's method reduces the multiplication count from $10$ to $4$ and the total operation count from $14$ to $8$. Furthermore, Horner's method achieves the theoretical lower bound on sequential polynomial evaluation over arbitrary fields."""


# ==============================================================================
# Question 4: algo-2023-q3b
# ==============================================================================
solutions["algo-2023-q3b"] = r"""### Solution

---

#### 1. Definitions and Algorithmic Characterization
In the analysis of polynomial evaluation algorithms (Horowitz & Sahni, Chapter 9), two fundamental variants of the straightforward evaluation paradigm are defined:

1. **`NStraightEval` (Naïve Straightforward Evaluation)**:
   - Computes each term $a_i x^i$ independently from scratch without caching or reusing previously computed powers of $x$.
   - For degree $i$, it computes $x^i$ by performing $i - 1$ multiplications, followed by $1$ multiplication by $a_i$, requiring $i$ multiplications per non-zero term.
   - Total multiplications for degree $n$: $\sum_{i=1}^n i = \frac{n(n+1)}{2} = \Theta(n^2)$.
   - Additions: $n$.

2. **`SStraightEval` (Sequential / Reused-Power Straightforward Evaluation)**:
   - Reuses the power of $x$ from the previous term. Maintaining a running power accumulator $t$ ($t \leftarrow t \cdot x$), each successive power $x^i$ requires only **one multiplication**.
   - For sparse polynomials, `SStraightEval` steps between non-zero exponents using $t \leftarrow t \cdot x^{e_i - e_{i-1}}$. For a dense polynomial, $e_i - e_{i-1} = 1$.
   - Total multiplications for degree $n$: $(n - 1) \text{ [for powers]} + n \text{ [for coefficients]} = 2n - 1 = \Theta(n)$.
   - Additions: $n$.

---

#### 2. Tracing `NStraightEval` on $A(x) = 5x^4 - 3x^3 + 4x^2 - 9x + 1$ at $x = 2$

##### Parameters:
- Degree: $n = 4$
- Coefficients: $a_4 = 5$, $a_3 = -3$, $a_2 = 4$, $a_1 = -9$, $a_0 = 1$
- $x = 2$

##### Detailed Operation Trace:
- **Term 4 ($a_4 x^4$)**:
  - Compute $x^4 = 2 \times 2 \times 2 \times 2$ $\to$ $3$ multiplications.
  - Multiply by $a_4$: $5 \times 16 = 80$ $\to$ $1$ multiplication.
  - Multiplications: $4$.
- **Term 3 ($a_3 x^3$)**:
  - Compute $x^3 = 2 \times 2 \times 2$ $\to$ $2$ multiplications.
  - Multiply by $a_3$: $-3 \times 8 = -24$ $\to$ $1$ multiplication.
  - Multiplications: $3$.
- **Term 2 ($a_2 x^2$)**:
  - Compute $x^2 = 2 \times 2$ $\to$ $1$ multiplication.
  - Multiply by $a_2$: $4 \times 4 = 16$ $\to$ $1$ multiplication.
  - Multiplications: $2$.
- **Term 1 ($a_1 x$)**:
  - Power $x^1 = 2$ $\to$ $0$ multiplications.
  - Multiply by $a_1$: $-9 \times 2 = -18$ $\to$ $1$ multiplication.
  - Multiplications: $1$.
- **Term 0 ($a_0$)**:
  - Constant term $1$ $\to$ $0$ multiplications.

##### Additions:
$$\text{Sum} = 80 + (-24) + 16 + (-18) + 1 = 56 + 16 - 18 + 1 = 72 - 18 + 1 = 54 + 1 = 55$$

##### Operation Summary for `NStraightEval`:
- Multiplications: $4 + 3 + 2 + 1 = 10$
- Additions: $4$
- **Total Operations**: $10 + 4 = 14$

---

#### 3. Tracing `SStraightEval` on $A(x) = 5x^4 - 3x^3 + 4x^2 - 9x + 1$ at $x = 2$

##### Pseudocode Structure:
```pascal
s := a[0];  // s = 1
t := 1;
for i := 1 to n do
{
    t := t * x;          // power accumulation
    s := s + a[i] * t;   // term evaluation and addition
}
```

##### Detailed Execution Trace:
- **Initialization**:
  - $s = a_0 = 1$
  - $t = 1$
- **Iteration 1 ($i = 1$, coefficient $a_1 = -9$)**:
  - Update power: $t = 1 \times 2 = 2$ ($1$ mult)
  - Compute term: $a_1 \times t = -9 \times 2 = -18$ ($1$ mult)
  - Accumulate sum: $s = 1 + (-18) = -17$ ($1$ add)
- **Iteration 2 ($i = 2$, coefficient $a_2 = 4$)**:
  - Update power: $t = 2 \times 2 = 4$ ($1$ mult)
  - Compute term: $a_2 \times t = 4 \times 4 = 16$ ($1$ mult)
  - Accumulate sum: $s = -17 + 16 = -1$ ($1$ add)
- **Iteration 3 ($i = 3$, coefficient $a_3 = -3$)**:
  - Update power: $t = 4 \times 2 = 8$ ($1$ mult)
  - Compute term: $a_3 \times t = -3 \times 8 = -24$ ($1$ mult)
  - Accumulate sum: $s = -1 + (-24) = -25$ ($1$ add)
- **Iteration 4 ($i = 4$, coefficient $a_4 = 5$)**:
  - Update power: $t = 8 \times 2 = 16$ ($1$ mult)
  - Compute term: $a_4 \times t = 5 \times 16 = 80$ ($1$ mult)
  - Accumulate sum: $s = -25 + 80 = 55$ ($1$ add)

##### Operation Summary for `SStraightEval`:
- Power Multiplications: $4$ (or $3$ if initialized with $t = x = 2$)
- Coefficient Multiplications: $4$
- Total Multiplications: $4 + 3 = 7$ multiplications
- Additions: $4$ additions
- **Total Operations**: $7 + 4 = 11$ operations

---

#### 4. Quantitative Efficiency Comparison

| Evaluation Metric | `NStraightEval` (Naïve) | `SStraightEval` (Sequential) | Horner's Method (Reference) |
|:---|:---:|:---:|:---:|
| **Formula for Multiplications** | $\frac{n(n+1)}{2}$ | $2n - 1$ | $n$ |
| **Multiplications for $n = 4$** | **$10$** | **$7$** | **$4$** |
| **Additions for $n = 4$** | **$4$** | **$4$** | **$4$** |
| **Total Operations ($n = 4$)** | **$14$** | **$11$** | **$8$** |
| **Multiplication Savings** | Baseline | **$30\%$ reduction** vs Naïve | **$60\%$ reduction** vs Naïve |
| **Asymptotic Complexity** | $\Theta(n^2)$ | $\Theta(n)$ | $\Theta(n)$ |
| **Redundancy** | Computes identical powers repeatedly | Reuses previous power via recurrence | Re-expresses polynomial into nested form |

##### Key Insights:
1. `SStraightEval` is **substantially more efficient** than `NStraightEval` because it replaces the quadratic power generation ($\frac{n(n-1)}{2}$ multiplications) with a single running multiplication per step ($n-1$ multiplications), reducing the asymptotic complexity from $\Theta(n^2)$ to $\Theta(n)$.
2. For $n = 4$, `SStraightEval` eliminates $3$ redundant multiplications.
3. While `SStraightEval` achieves $O(n)$ time complexity, Horner's algorithm further reduces the multiplication constant from $2n - 1$ to $n$, making Horner optimal for dense sequential evaluation."""


# ==============================================================================
# Question 5: algo-2023-q4a
# ==============================================================================
solutions["algo-2023-q4a"] = r"""### Solution

---

#### 1. Given Data Points & Objective
We are given 3 data points in the Cartesian plane:
$$(x_0, y_0) = (1, 1), \quad (x_1, y_1) = (2, 4), \quad (x_2, y_2) = (3, 9)$$
Our objectives are:
1. Construct the unique **Lagrange interpolating polynomial** $P(x)$ of degree at most $n - 1 = 3 - 1 = 2$.
2. Use $P(x)$ to estimate the value of $y$ at $x = 2.5$.

---

#### 2. Construction of Lagrange Basis Polynomials
The general formula for the Lagrange interpolating polynomial is:
$$P(x) = \sum_{i=0}^k y_i L_i(x)$$
where the Lagrange basis polynomials $L_i(x)$ are given by:
$$L_i(x) = \prod_{\substack{j=0 \\ j \ne i}}^k \frac{x - x_j}{x_i - x_j}$$

For $k = 2$ ($3$ points):

##### Step 2.1: Basis Polynomial $L_0(x)$ (for $x_0 = 1$):
$$\begin{aligned}
L_0(x) &= \frac{(x - x_1)(x - x_2)}{(x_0 - x_1)(x_0 - x_2)} \\
&= \frac{(x - 2)(x - 3)}{(1 - 2)(1 - 3)} \\
&= \frac{x^2 - 5x + 6}{(-1)(-2)} \\
&= \frac{x^2 - 5x + 6}{2}
\end{aligned}$$

##### Step 2.2: Basis Polynomial $L_1(x)$ (for $x_1 = 2$):
$$\begin{aligned}
L_1(x) &= \frac{(x - x_0)(x - x_2)}{(x_1 - x_0)(x_1 - x_2)} \\
&= \frac{(x - 1)(x - 3)}{(2 - 1)(2 - 3)} \\
&= \frac{x^2 - 4x + 3}{(1)(-1)} \\
&= -(x^2 - 4x + 3) = -x^2 + 4x - 3
\end{aligned}$$

##### Step 2.3: Basis Polynomial $L_2(x)$ (for $x_2 = 3$):
$$\begin{aligned}
L_2(x) &= \frac{(x - x_0)(x - x_1)}{(x_2 - x_0)(x_2 - x_1)} \\
&= \frac{(x - 1)(x - 2)}{(3 - 1)(3 - 2)} \\
&= \frac{x^2 - 3x + 2}{(2)(1)} \\
&= \frac{x^2 - 3x + 2}{2}
\end{aligned}$$

---

#### 3. Linear Combination & Algebraic Simplification
Substitute $y_0 = 1$, $y_1 = 4$, $y_2 = 9$ into $P(x) = y_0 L_0(x) + y_1 L_1(x) + y_2 L_2(x)$:
$$P(x) = 1 \cdot \left(\frac{x^2 - 5x + 6}{2}\right) + 4 \cdot (-x^2 + 4x - 3) + 9 \cdot \left(\frac{x^2 - 3x + 2}{2}\right)$$

Express with a common denominator of $2$:
$$P(x) = \frac{(x^2 - 5x + 6) - 8(x^2 - 4x + 3) + 9(x^2 - 3x + 2)}{2}$$

Expand the numerator term by term:
- **$x^2$ coefficient**:
  $$1 - 8 + 9 = 2$$
- **$x$ coefficient**:
  $$-5 - 8(-4) + 9(-3) = -5 + 32 - 27 = 0$$
- **Constant term**:
  $$6 - 8(3) + 9(2) = 6 - 24 + 18 = 0$$

Putting it together:
$$P(x) = \frac{2x^2 + 0x + 0}{2} = x^2$$

$$\mathbf{P(x) = x^2}$$

---

#### 4. Verification at Given Data Points
- $P(x_0) = P(1) = 1^2 = 1 = y_0$ $\quad \checkmark$
- $P(x_1) = P(2) = 2^2 = 4 = y_1$ $\quad \checkmark$
- $P(x_2) = P(3) = 3^2 = 9 = y_2$ $\quad \checkmark$

The constructed polynomial passes exactly through all three given points.

---

#### 5. Estimation of $y$ at $x = 2.5$

##### Method A: Using the Simplified Polynomial $P(x) = x^2$
$$P(2.5) = (2.5)^2 = \mathbf{6.25}$$

##### Method B: Direct Evaluation via Lagrange Basis at $x = 2.5$
Evaluate each basis function at $x = 2.5$:
$$\begin{aligned}
L_0(2.5) &= \frac{(2.5 - 2)(2.5 - 3)}{2} = \frac{(0.5)(-0.5)}{2} = \frac{-0.25}{2} = -0.125 \\
L_1(2.5) &= -(2.5 - 1)(2.5 - 3) = -(1.5)(-0.5) = 0.75 \\
L_2(2.5) &= \frac{(2.5 - 1)(2.5 - 2)}{2} = \frac{(1.5)(0.5)}{2} = \frac{0.75}{2} = 0.375
\end{aligned}$$

Sum the weighted basis values:
$$\begin{aligned}
P(2.5) &= y_0 L_0(2.5) + y_1 L_1(2.5) + y_2 L_2(2.5) \\
&= 1(-0.125) + 4(0.75) + 9(0.375) \\
&= -0.125 + 3.000 + 3.375 \\
&= \mathbf{6.25}
\end{aligned}$$

Both methods yield the exact estimated value:
$$\mathbf{y(2.5) = 6.25}$$"""


# ==============================================================================
# Question 6: algo-2023-q4b
# ==============================================================================
solutions["algo-2023-q4b"] = r"""### Solution

---

#### 1. Introduction & The Sequential Baseline
Horner's Rule is widely celebrated as the optimal algorithm for evaluating a dense polynomial sequentially on a single-processor CPU, requiring only $n$ multiplications and $n$ additions (matching the theoretical arithmetic lower bounds for arbitrary dense polynomials). 

However, in modern computing architectures and specific algebraic structures, the **Straightforward Evaluation Method** can be **significantly more efficient** than Horner's algorithm. The primary reasons stem from:
1. **Parallelism and Circuit Depth (Independent terms vs. Serial Data Dependency)**
2. **Extreme Polynomial Sparsity with Large Exponents (Binary Exponentiation)**
3. **Special Input Arguments ($x = 0, \pm 1$)**
4. **Amortized Multi-Polynomial Evaluation (Shared Power Caching)**

---

#### 2. Way 1: Parallel and Distributed Computation (Circuit Depth)

##### The Limitation of Horner's Rule:
Horner's recurrence is strictly sequential:
$$p_{i-1} = p_i \cdot x + a_{i-1}$$
Each step depends directly on the result of the immediately preceding step (a **loop-carried data dependency** of length $n$). Consequently:
- **Parallel Circuit Depth / Span**: $\Omega(n)$ sequential steps.
- Multiple processing units (SIMD lanes, GPU threads, multicore CPUs) are forced to idle waiting for $p_i$.

##### The Straightforward Advantage:
In the straightforward method, the polynomial is expressed as a sum of independent terms:
$$P(x) = \sum_{i=0}^n T_i(x), \quad \text{where } T_i(x) = a_i x^i$$
- **Step 1 (Parallel Powers)**: Using parallel prefix doubling, all powers $x, x^2, x^4, \dots, x^n$ can be computed across $n$ processors in $O(\log n)$ parallel time.
- **Step 2 (Parallel Coefficient Multiplication)**: All $n$ products $a_i \cdot x^i$ are computed simultaneously in $O(1)$ parallel time.
- **Step 3 (Parallel Reduction Addition)**: The terms are summed using a balanced binary addition tree in $O(\log n)$ parallel depth.

$$\text{Parallel Time Complexity: } \mathbf{O(\log n)} \quad \text{vs.} \quad \text{Horner: } \mathbf{\Omega(n)}$$

##### Concrete Example:
For $n = 1024$ on a GPU:
- Horner's rule requires $\mathbf{1024}$ sequential dependent clock cycles.
- Straightforward method executes in $\approx 2 \log_2(1024) = \mathbf{20}$ parallel steps, running over **$50 \times$ faster**.

---

#### 3. Way 2: Extremely Sparse Polynomials with Massive Degrees

##### The Limitation of Horner's Rule:
Standard Horner's rule steps sequentially through every power from $n$ down to $0$. When degrees are huge but very few non-zero coefficients exist, Horner wastes massive time multiplying zeros by $x$.

##### The Straightforward Advantage:
Using **Fast Modular / Binary Exponentiation (Repeated Squaring)**, computing $x^k$ takes only $O(\log k)$ multiplications. The straightforward method skips all zero-coefficient terms entirely and evaluates only the $m$ non-zero terms.

##### Concrete Example:
Consider the sparse polynomial:
$$P(x) = x^{1,000,000} + 3x^2 + 5, \quad \text{evaluated at } x = 2$$
- **Standard Horner's Rule**:
  - Must iterate through all $1,000,000$ degrees.
  - Multiplications: $1,000,000$.
  - Additions: $1,000,000$.
  - Total operations: **$2,000,000$ operations**.
- **Straightforward Method with Binary Exponentiation**:
  - Exponent $1,000,000$ in binary has $20$ bits. Computing $2^{1,000,000}$ takes $\lfloor \log_2(10^6) \rfloor + \nu(10^6) - 1 = 19 + 7 - 1 = 25$ multiplications.
  - Compute $2^2$: $1$ multiplication.
  - Compute $3 \times 2^2$: $1$ multiplication.
  - Additions: $2$ additions ($2^{1,000,000} + 12 + 5$).
  - Total operations: **$\approx 27$ multiplications and $2$ additions = $29$ operations**!
- **Improvement**: Straightforward evaluation is over **$68,000 \times$ faster** than standard Horner's rule.

---

#### 4. Way 3: Evaluation at Special Input Points ($x = 0, \pm 1$)

When evaluating at trivial points, Horner's method executes redundant arithmetic loops unless surrounded by special branch checks:
1. **At $x = 0$**:
   - *Straightforward Method*: Immediately observes $x^i = 0$ for all $i \ge 1$ and returns $a_0$ in **$O(1)$ time** (zero multiplications, zero additions).
   - *Horner's Method*: Unconditionally performs $n$ loop iterations of $p \leftarrow p \cdot 0 + a_i$, costing $n$ multiplications and $n$ additions.
2. **At $x = 1$**:
   - *Straightforward Method*: Since $1^i = 1$, $P(1) = \sum_{i=0}^n a_i$. It requires **zero multiplications** and exactly $n$ additions.
   - *Horner's Method*: Performs $n$ multiplications by $1$ and $n$ additions.
3. **At $x = -1$**:
   - *Straightforward Method*: Requires **zero multiplications**—terms simply alternate signs based on power parity: $P(-1) = a_0 - a_1 + a_2 - a_3 + \dots$
   - *Horner's Method*: Executes $n$ full multiplications by $-1$.

---

#### 5. Way 4: Amortized Batch Evaluation Across Multiple Polynomials
Suppose a system needs to evaluate $M$ distinct polynomials $A_1(x), A_2(x), \dots, A_M(x)$ of degree $n$ at the **same evaluation point $x$**:
- **Horner's Method**: Because powers of $x$ are nested inside each individual polynomial's coefficients, no intermediate products can be shared.
  $$\text{Total Multiplications} = M \times n$$
- **Straightforward Method**: The powers of $x$ ($x, x^2, x^3, \dots, x^n$) are computed **once** in $n - 1$ multiplications and cached in a lookup table.
  For each polynomial $A_j(x)$, evaluation requires only $n$ scalar multiplications and $n$ additions.
  $$\text{Total Multiplications} = (n - 1) + M \times n$$
  When $M$ is large and terms are sparse, power caching delivers superior cache locality and throughput.

---

#### 6. Summary Comparison Matrix

| Evaluation Scenario | Straightforward Method | Horner's Rule | Winner |
|:---|:---|:---|:---:|
| **Sequential Dense Evaluation** | $O(n^2)$ naive / $2n-1$ sequential | $n$ mults, $n$ adds | **Horner** |
| **Parallel Hardware (GPU / SIMD)** | **$O(\log n)$ parallel depth** via reduction tree | $\Omega(n)$ sequential dependency chain | **Straightforward** |
| **Ultra-Sparse with Giant Exponent** | **$O(m \log k)$** via repeated squaring | $O(k)$ steps through all intermediate powers | **Straightforward** |
| **Trivial Points ($x = 0, \pm 1$)** | **$0$ multiplications** (direct inspection / summation) | $n$ loop iterations multiplying by $0$ or $\pm 1$ | **Straightforward** |
| **Shared Multi-Polynomial Evaluation** | Powers precomputed once; shared across polynomials | Powers cannot be factored out or shared | **Straightforward** |"""


# ==============================================================================
# Question 7: algo-2023-q4c
# ==============================================================================
solutions["algo-2023-q4c"] = r"""### Solution

---

#### 1. Parameter Derivation from Roll Number $R = 107001$

##### Roll Number Digits:
The student roll number is $R = 107001$.
Its individual digits, from Most Significant Digit (MSD) to Least Significant Digit (LSD), are:
$$\text{Digits of } R = [1, 0, 7, 0, 0, 1]$$
- $d_0 = 1$ (Least Significant Digit - LSD)
- $d_1 = 0$
- $d_2 = 0$
- $d_3 = 7$
- $d_4 = 0$
- $d_5 = 1$ (Most Significant Digit - MSD)

##### Derivation of Maximum Degree $k$:
- Sum of digits:
  $$S = 1 + 0 + 7 + 0 + 0 + 1 = 9$$
- Remainder modulo $5$:
  $$S \bmod 5 = 9 \bmod 5 = 4$$
- Highest power $k$:
  $$k = (S \bmod 5) + 3 = 4 + 3 = \mathbf{7}$$
Thus, the sparse polynomial $P(x)$ has highest degree $\mathbf{k = 7}$.

---

#### 2. Construction of the Sparse Polynomial $P(x)$
The general polynomial format is:
$$P(x) = C_k x^k + C_{k-1} x^{k-1} + \dots + C_1 x + C_0$$

The problem specifies:
> *"Coefficient $C_i =$ Alternating digits of the roll number, starting from the least significant digit."*

Assigning the digits of $R = 107001$ starting from the least significant digit ($d_0 = 1$):
- $C_0 = d_0 = 1$
- $C_1 = d_1 = 0$
- $C_2 = d_2 = 0$
- $C_3 = d_3 = 7$
- $C_4 = d_4 = 0$
- $C_5 = d_5 = 1$
- Continuing the pattern for degree $k = 7$:
  - $C_6 = 0$
  - $C_7 = 1$ (leading non-zero coefficient to ensure degree $7$)

*(Note: If alternating digits of the roll number from LSD $[d_0, d_2, d_4] = [1, 0, 0]$ were assigned to alternating powers, the resulting polynomial is also sparse and evaluated identically using the algorithm below).*

Thus, the sparse polynomial $P(x)$ is:
$$\mathbf{P(x) = x^7 + x^5 + 7x^3 + 1}$$

##### Sparse List of Non-Zero Terms:
We store only the $m = 4$ non-zero terms as pairs of $(\text{coefficient}, \text{exponent}) = (a_{k_i}, k_i)$:
$$\{(a_{k_1}, k_1), (a_{k_2}, k_2), (a_{k_3}, k_3), (a_{k_4}, k_4)\} = \{(1, 7), (1, 5), (7, 3), (1, 0)\}$$
Here:
- $k_1 = 7, \quad a_{k_1} = 1$
- $k_2 = 5, \quad a_{k_2} = 1$
- $k_3 = 3, \quad a_{k_3} = 7$
- $k_4 = 0, \quad a_{k_4} = 1$

Notice the zero coefficients that are skipped: $C_6 = 0, C_4 = 0, C_2 = 0, C_1 = 0$.

---

#### 3. Sparse Horner's Algorithm Mechanics (Lecture 6, Slides 13–14)
Standard Horner's rule steps through every consecutive power $x^7, x^6, \dots, x^0$.
For a sparse polynomial, the **Optimized Sparse Horner Algorithm** jumps directly between consecutive non-zero powers:

$$\begin{aligned}
\text{Initialization:} \quad & p = a_{k_1} \\
\text{For } i = 1 \text{ to } m - 1: \quad & p = p \cdot x^{k_i - k_{i+1}} + a_{k_{i+1}} \\
\text{Final Step (if } k_m > 0\text{):} \quad & p = p \cdot x^{k_m}
\end{aligned}$$

Here, the exponent jump factor between consecutive non-zero terms is $\Delta k_i = k_i - k_{i+1}$.

---

#### 4. Step-by-Step Evaluation at $x = 2$

##### Initialization ($i = 1$):
- Start with the coefficient of the highest-degree term:
  $$p = a_{k_1} = a_7 = \mathbf{1}$$

##### Iteration 1 ($i = 1 \to 2$, jumping from $k_1 = 7$ to $k_2 = 5$):
- Exponent difference:
  $$\Delta k_1 = k_1 - k_2 = 7 - 5 = 2$$
- Multiply running accumulator by $x^{\Delta k_1} = 2^2 = 4$:
  $$p \cdot x^2 = 1 \times 4 = 4$$
- Add next non-zero coefficient $a_{k_2} = a_5 = 1$:
  $$p = 4 + 1 = \mathbf{5}$$
  *(Terms $C_6 x^6$ skipped completely!)*

##### Iteration 2 ($i = 2 \to 3$, jumping from $k_2 = 5$ to $k_3 = 3$):
- Exponent difference:
  $$\Delta k_2 = k_2 - k_3 = 5 - 3 = 2$$
- Multiply running accumulator by $x^{\Delta k_2} = 2^2 = 4$:
  $$p \cdot x^2 = 5 \times 4 = 20$$
- Add next non-zero coefficient $a_{k_3} = a_3 = 7$:
  $$p = 20 + 7 = \mathbf{27}$$
  *(Term $C_4 x^4$ skipped completely!)*

##### Iteration 3 ($i = 3 \to 4$, jumping from $k_3 = 3$ to $k_4 = 0$):
- Exponent difference:
  $$\Delta k_3 = k_3 - k_4 = 3 - 0 = 3$$
- Multiply running accumulator by $x^{\Delta k_3} = 2^3 = 8$:
  $$p \cdot x^3 = 27 \times 8 = 216$$
- Add constant term $a_{k_4} = a_0 = 1$:
  $$p = 216 + 1 = \mathbf{217}$$
  *(Terms $C_2 x^2$ and $C_1 x$ skipped completely!)*

Since $k_4 = 0$, no final multiplication is required.
$$\mathbf{P(2) = 217}$$

---

#### 5. Verification by Direct Substitution
Evaluate each term of $P(x) = x^7 + x^5 + 7x^3 + 1$ directly at $x = 2$:
$$\begin{aligned}
x^7 &= 2^7 = 128 \\
x^5 &= 2^5 = 32 \\
7x^3 &= 7(2^3) = 7(8) = 56 \\
1 &= 1
\end{aligned}$$
Summing:
$$P(2) = 128 + 32 + 56 + 1 = 160 + 57 = \mathbf{217}$$
The direct calculation perfectly confirms the result.

---

#### 6. Efficiency Gains from Sparse Optimization

| Operation Type | Standard Dense Horner's Rule | Sparse Horner Optimization | Savings / Improvement |
|:---|:---:|:---:|:---:|
| **Zero Terms Processed** | 4 zero terms ($x^6, x^4, x^2, x^1$) evaluated with multiply-by-0 and add-0 | **0** (all 4 zero terms completely bypassed) | **$100\%$ zero-skipping** |
| **Additions** | $7$ additions | **$3$ additions** ($+1, +7, +1$) | **$57.1\%$ reduction** (4 fewer additions) |
| **Multiplications** | $7$ sequential multiplications by $x$ | $1$ (for $2^2$) $+ 1$ (for $2^3$) $+ 3$ running mults $= 5$ mults | Fewer pipeline stalls |
| **Memory Footprint** | $k + 1 = 8$ array slots | $2m = 8$ slots for $(a_i, k_i)$ pairs (for large $k$, $O(m) \ll O(k)$) | Space optimal for sparse input |"""


# ==============================================================================
# Question 8: algo-2020-q6b
# ==============================================================================
solutions["algo-2020-q6b"] = r"""### Solution

---

#### 1. Problem Formulation & Modular Transformation Overview
We are asked to compute the arithmetic expression:
$$X = 18 + 23 \times 31$$
using a **modular arithmetic transformation (Residue Number System - RNS)** with coprime moduli:
$$P_1 = 13, \quad P_2 = 19$$

##### Properties of the Moduli:
- $P_1 = 13$ and $P_2 = 19$ are distinct prime numbers.
- $\gcd(P_1, P_2) = \gcd(13, 19) = 1$.
- Total dynamic range:
  $$M = P_1 \times P_2 = 13 \times 19 = 247$$

In modular arithmetic representation, any integer $X \in [0, M - 1] = [0, 246]$ is uniquely represented by its residue tuple:
$$X \leftrightarrow (x_1, x_2) = (X \bmod 13, \; X \bmod 19)$$

---

#### 2. Step 1: Forward Modular Transformation
We map each operand $18, 23, 31$ into its residue tuple $(A \bmod 13, A \bmod 19)$:

1. **For $18$**:
   $$\begin{aligned}
   18 \bmod 13 &= 5 \\
   18 \bmod 19 &= 18
   \end{aligned}
   \implies [18] = (5, 18)$$

2. **For $23$**:
   $$\begin{aligned}
   23 \bmod 13 &= 10 \\
   23 \bmod 19 &= 4
   \end{aligned}
   \implies [23] = (10, 4)$$

3. **For $31$**:
   $$\begin{aligned}
   31 \bmod 13 &= 5 \quad (31 = 2 \times 13 + 5) \\
   31 \bmod 19 &= 12 \quad (31 = 1 \times 19 + 12)
   \end{aligned}
   \implies [31] = (5, 12)$$

---

#### 3. Step 2: Parallel Modular Arithmetic Computation
We compute $[X] = [18] + [23] \times [31]$ by evaluating each modular channel independently without cross-channel carries:

##### Channel 1 (Modulo $P_1 = 13$):
$$\begin{aligned}
x_1 &= (18 + 23 \times 31) \bmod 13 \\
&= (5 + (10 \times 5)) \bmod 13 \\
&= (5 + 50) \bmod 13
\end{aligned}$$
Since $50 = 3 \times 13 + 11 \equiv 11 \pmod{13}$:
$$x_1 = (5 + 11) \bmod 13 = 16 \bmod 13 = \mathbf{3}$$

##### Channel 2 (Modulo $P_2 = 19$):
$$\begin{aligned}
x_2 &= (18 + 23 \times 31) \bmod 19 \\
&= (18 + (4 \times 12)) \bmod 19 \\
&= (18 + 48) \bmod 19
\end{aligned}$$
Since $48 = 2 \times 19 + 10 \equiv 10 \pmod{19}$:
$$x_2 = (18 + 10) \bmod 19 = 28 \bmod 19 = \mathbf{9}$$

Thus, the modular residue representation of the result is:
$$\mathbf{[X] = (x_1, x_2) = (3, 9)}$$

---

#### 4. Step 3: Reverse Modular Transformation via Chinese Remainder Theorem
We now reconstruct the integer $x$ satisfying:
$$\begin{cases}
x \equiv 3 \pmod{13} \\
x \equiv 9 \pmod{19}
\end{cases}$$

##### Compute Partial Moduli:
- $M = 13 \times 19 = 247$
- $M_1 = \frac{M}{P_1} = \frac{247}{13} = 19$
- $M_2 = \frac{M}{P_2} = \frac{247}{19} = 13$

##### Compute Modular Multiplicative Inverses via Extended Euclidean Algorithm:
1. **Finding $y_1$ such that $19 y_1 \equiv 1 \pmod{13}$**:
   - Division steps:
     $$\begin{aligned}
     19 &= 1 \times 13 + 6 \\
     13 &= 2 \times 6 + 1 \\
     6 &= 6 \times 1 + 0
     \end{aligned}$$
   - Back-substitution:
     $$1 = 13 - 2 \times 6 = 13 - 2 \times (19 - 1 \times 13) = 3 \times 13 - 2 \times 19$$
   - Taking modulo $13$:
     $$-2 \times 19 \equiv 1 \pmod{13} \implies y_1 \equiv -2 \equiv 11 \pmod{13}$$
   - Check: $19 \times 11 = 209 = 16 \times 13 + 1 \equiv 1 \pmod{13}$ $\quad \checkmark$

2. **Finding $y_2$ such that $13 y_2 \equiv 1 \pmod{19}$**:
   - From the same Bézout identity:
     $$1 = 3 \times 13 - 2 \times 19$$
   - Taking modulo $19$:
     $$3 \times 13 \equiv 1 \pmod{19} \implies y_2 = 3$$
   - Check: $13 \times 3 = 39 = 2 \times 19 + 1 \equiv 1 \pmod{19}$ $\quad \checkmark$

##### CRT Reconstruction:
$$x = (a_1 M_1 y_1 + a_2 M_2 y_2) \bmod M$$
Substitute the values:
- $a_1 M_1 y_1 = 3 \times 19 \times 11 = 3 \times 209 = 627$
- $a_2 M_2 y_2 = 9 \times 13 \times 3 = 9 \times 39 = 351$

Summing:
$$\Sigma = 627 + 351 = 978$$

Reduce modulo $M = 247$:
$$978 = 3 \times 247 + 237$$
$$\mathbf{x = 237}$$

---

#### 5. Verification & Dynamic Range Analysis

##### Verification of Congruences:
- $237 \bmod 13 = 237 - 18 \times 13 = 237 - 234 = 3$ $\quad \checkmark$
- $237 \bmod 19 = 237 - 12 \times 19 = 237 - 228 = 9$ $\quad \checkmark$

##### Exact Integer Calculation:
In standard integer arithmetic without modular restriction:
$$18 + 23 \times 31 = 18 + 713 = 731$$

##### Relationship Between Exact Result and Modular Output:
$$731 = 2 \times 247 + 237 \implies 731 \equiv \mathbf{237} \pmod{247}$$
- Because the given moduli yield a dynamic range of $M = 247 < 731$, the result obtained by the modular arithmetic transformation is the exact value modulo $247$, namely **$237$**.
- In practical computer systems using residue number arithmetic, the modulus product $M = \prod P_i$ is chosen large enough to exceed the maximum possible calculation to prevent overflow (e.g., choosing a third prime $P_3 = 5$ gives $M = 1235 > 731$, uniquely recovering the exact integer $731$)."""


# ==============================================================================
# Question 9: algo-2019-q6c
# ==============================================================================
solutions["algo-2019-q6c"] = r"""### Solution

---

#### 1. Definition of Algebraic Simplification
In algorithm design, computational algebra, and compiler optimization:
- **Algebraic Simplification** refers to the computational technique of re-expressing, factoring, or transforming an algebraic formula, expression, or polynomial into an algebraically equivalent representation such that the total number of arithmetic operations (multiplications, additions, divisions) required to evaluate or manipulate it is minimized.
- Rather than evaluating mathematical formulas in their naive, verbatim structure, algebraic simplification exploits fundamental algebraic identities—such as the distributive law $a(b + c) = ab + ac$, associative laws, polynomial factorization, and domain transformations—to achieve optimal computational complexity.

---

#### 2. Principle of Algebraic Simplification
The core principles underlying algebraic simplification are:
1. **Redundancy Elimination**: Identifying and eliminating repeated computations (e.g., recomputing identical powers $x^i$).
2. **Strength Reduction / Parenthesization**: Replacing expensive operations (like higher-degree power multiplications) with cheaper operations (iterative multiplications or additions).
3. **Domain Transformation**: Transforming representations from one domain to another where the target operation is asymptotically cheaper:
   - Evaluation-Interpolation (Multiplying polynomials pointwise in $O(n)$ time instead of $O(n^2)$ coefficient convolution).
   - Modular Arithmetic (Transforming large multi-precision integer operations into parallel single-word operations).
   - Frequency Domain (Fast Fourier Transform).

---

#### 3. Dense Polynomial Representation

##### Formal Definition:
A polynomial $A(x) = \sum_{i=0}^n a_i x^i$ of degree $n$ is defined as **dense** when most or all of its coefficients $a_i$ ($0 \le i \le n$) are non-zero.
In computer memory, a dense polynomial is represented by storing its degree $n$ followed by a contiguous ordered sequence of all $n + 1$ coefficients:
$$\langle n, \; a_n, \; a_{n-1}, \; a_{n-2}, \; \dots, \; a_1, \; a_0 \rangle$$

##### Characteristics:
- **Memory Structure**: Stored in a contiguous array of size $n + 2$ (or $n + 1$ with degree inferred).
- **Direct Indexing**: The coefficient of $x^i$ is accessed in $O(1)$ constant time via array index `A[i]`.
- **Optimal Density**: Highly compact and cache-friendly when non-zero terms dominate.
- **Limitation (Sparsity Inefficiency)**: For a sparse polynomial such as $P(x) = x^{1000} + 1$, dense representation requires $1002$ memory locations, $999$ of which are wasteful zeros.

---

#### 4. Applying Algebraic Simplification to Dense Polynomial Representation
On dense polynomials, algebraic simplification manifests through three principal algorithms:

##### 1. Horner's Rule (Nested Parenthesization)
- **Problem**: Naive evaluation computes each term $a_i x^i$ separately:
  $$A(x) = a_n (x \cdot x \cdots x) + a_{n-1} (x \cdot x \cdots x) + \dots + a_1 x + a_0$$
  This requires $\sum_{i=1}^n i = \frac{n(n+1)}{2} = O(n^2)$ multiplications and $n$ additions.
- **Simplification Principle**: By repeatedly applying the distributive property, the dense array of coefficients is factored into a nested structure:
  $$A(x) = (((a_n x + a_{n-1})x + a_{n-2})x \dots + a_1)x + a_0$$
- **Iterative Recurrence**:
  $$p_n = a_n, \quad p_{i-1} = p_i \cdot x + a_{i-1} \quad (i = n, \dots, 1)$$
- **Complexity Impact**: Reduces multiplications from $O(n^2)$ to exactly $n$, achieving optimal $\Theta(n)$ time and constant $O(1)$ space.

##### 2. Synthetic Division and Polynomial Deflation
- **Problem**: Finding roots of $A(x)$ requires dividing $A(x)$ by $(x - r)$ to extract a linear factor, which traditionally requires long polynomial division.
- **Simplification Principle**: Synthetic division reuses the dense array directly. When evaluating $A(r)$ via Horner's rule, the intermediate values $p_n, p_{n-1}, \dots, p_1$ generated in the dense register are precisely the coefficients of the deflated quotient polynomial $Q(x)$ of degree $n - 1$:
  $$A(x) = (x - r) Q(x) + R$$
  where $Q(x) = p_n x^{n-1} + p_{n-1} x^{n-2} + \dots + p_1$ and remainder $R = p_0 = A(r)$.
- **Complexity Impact**: Deflates the polynomial in $O(n)$ time without performing actual division.

##### 3. Polynomial Multiplication via Evaluation and Interpolation
- **Problem**: Multiplying two dense polynomials $A(x)$ and $B(x)$ of degree $n$ via direct convolution costs $O(n^2)$ coefficient multiplications.
- **Simplification Principle**: Instead of convolving in coefficient space, the dense polynomials are evaluated at $2n + 1$ distinct points. Multiplying these values pointwise requires only $2n + 1$ scalar multiplications. The result is then interpolated back to dense coefficient form.
- When evaluation points are chosen as complex roots of unity (Fast Fourier Transform), this transformation reduces dense multiplication complexity from $O(n^2)$ to $O(n \log n)$.

---

#### 5. Comparison: Dense vs. Sparse Representation

| Feature / Metric | Dense Representation | Sparse Representation |
|:---|:---|:---|
| **Storage Scheme** | Degree $n$ followed by all $n + 1$ coefficients: $\langle n, a_n, \dots, a_0 \rangle$ | Only non-zero pairs: $\langle (a_{k_1}, k_1), \dots, (a_{k_m}, k_m) \rangle$ |
| **Coefficient Access** | Direct $O(1)$ array indexing | $O(\log m)$ binary search or $O(m)$ linked traversal |
| **Best Suited For** | Polynomials where most coefficients are non-zero | Polynomials with large gaps / high degree and few terms |
| **Horner Evaluation** | Standard linear scan: $n$ mults, $n$ adds | Jump between exponents: $p \leftarrow p \cdot x^{\Delta k} + a_{next}$ |
| **Wasteful Scenario** | Huge exponents with few terms ($x^{1000} + 1$ takes 1002 slots) | Fully dense polynomials (stores exponents redundantly) |"""

# Write out the solutions file
out_data = {
    "topic_id": 6,
    "keyword": "#AlgebraicSimplification",
    "solutions": solutions
}

with open(OUT_FILE, "w", encoding="utf-8") as f:
    json.dump(out_data, f, indent=2, ensure_ascii=False)

print(f"Successfully generated {len(solutions)} solutions in {OUT_FILE}")
