# PROGRAMMING PARADIGMS - COMPREHENSIVE EXAM QUESTION BANK
## Units 4, 5, 6 (Functional, Logic & Concurrent Programming)
### 8-Mark Quality Answers with Examples & Diagrams

---

## TABLE OF CONTENTS

### UNIT 4: Functional Programming (7 hours)
1. Lambda Expressions
2. Higher-Order Functions
3. Referential Transparency
4. Tail Recursion
5. Currying
6. List Comprehensions
7. Lazy Evaluation
8. First-Class Functions
9. Immutability
10. Monads (Intro)

### UNIT 5: Logic Programming (6 hours)
1. Horn Clauses
2. Unification
3. Backtracking
4. Arithmetic in Logic
5. Cut Operator
6. List Processing
7. Generate-and-Test
8. Closed-World Assumption
9. Database Manipulation
10. Declarative vs Procedural

### UNIT 6: Concurrent & Parallel Programming (8 hours)
1. Race Conditions
2. Binary Semaphores
3. Deadlocks
4. Synchronization (Java)
5. Monitors
6. Message Passing
7. Data Parallelism
8. Context Switching
9. Actor Model
10. Producer-Consumer Problem

---

# UNIT 4: FUNCTIONAL PROGRAMMING

## Q1: Lambda Expressions (Apply) [8 Marks]

**Question:** Write a nameless lambda expression in Scheme or Python that accepts two numeric parameters, b (base) and h (height), to calculate the area of a triangle (0.5×b×h).

### COMPREHENSIVE ANSWER:

**What are Lambda Expressions?**

Lambda expressions (anonymous functions) are fundamental constructs in functional programming that allow functions to be created without explicit naming. They are:
- **Unnamed:** No function name required
- **First-class values:** Can be assigned, passed, returned
- **Expressions:** Evaluate to function objects
- **Single operation:** Typically encapsulate one logical computation

**Example Implementation:**

```python
# Python Lambda Expression
triangle_area = lambda b, h: 0.5 * b * h

# Usage
area = triangle_area(10, 5)  # Returns 25.0

# Direct invocation
result = (lambda b, h: 0.5 * b * h)(10, 5)  # Returns 25.0
```

```scheme
;; Scheme Lambda Expression
(define triangle-area (lambda (b h) (* 0.5 b h)))

;; Usage
(triangle-area 10 5)  ;; Returns 25.0

;; Direct invocation
((lambda (b h) (* 0.5 b h)) 10 5)  ;; Returns 25.0
```

**Functional Programming Principles Demonstrated:**

| Principle | Explanation | Example |
|-----------|-------------|----------|
| **Immutability** | Parameters (b, h) not modified | Values passed in, used as-is |
| **Referential Transparency** | Same inputs → same output always | triangle_area(10,5) always = 25 |
| **Purity** | No side effects on external state | No globals modified |
| **First-Class Status** | Can be passed to other functions | `map(lambda x: x*2, [1,2,3])` |

**Why Lambda Expressions Matter:**

1. **Reduce Boilerplate:** No need for full function definition
2. **Enable Functional Composition:** Combine with map, filter, reduce
3. **Support Callbacks:** Pass behavior directly to higher-order functions
4. **Mathematical Foundation:** Embody lambda calculus theory

**Diagram: Lambda Expression Flow**

```
Input Parameters    Lambda Body         Output
─────────────────────────────────────────────────
  b = 10      ┌──────────────────┐
  h = 5   →   │  0.5 * b * h     │  →  25.0
              │  (computation)   │
              └──────────────────┘
```

**Comparison with Named Functions:**

```python
# Traditional approach (verbose)
def triangle_area(b, h):
    return 0.5 * b * h

# Lambda approach (concise)
triangle_area = lambda b, h: 0.5 * b * h

# Both achieve same result, lambda more suitable for one-time use
```

**Key Takeaway:** Lambda expressions are powerful abstractions enabling concise, composable functional programming while reducing verbosity and improving code clarity.

## Q2: Higher-Order Functions (Apply) [8 Marks]

**Question:** Using the map function and a lambda expression, demonstrate how you would multiply every element in a numeric list by 10 in a single line of code.

### COMPREHENSIVE ANSWER:

**What are Higher-Order Functions?**

Higher-order functions are functions that:
- Accept other functions as parameters (callbacks)
- Return functions as results (closures)
- Operate on function abstractions
- Enable functional composition

**The Map Function Explained:**

Map applies a transformation function to every element in a collection:

```python
# Standard map with lambda
numbers = [1, 2, 3, 4, 5]
result = list(map(lambda x: x * 10, numbers))
# Output: [10, 20, 30, 40, 50]

# One-liner that's clean and functional
print(list(map(lambda x: x * 10, [1, 2, 3, 4, 5])))
```

**Schematic Diagram: Map Operation**

```
Original List        Map Function        Transformed List
─────────────────────────────────────────────────────────

[1, 2, 3, 4, 5]     lambda x: x*10     [10, 20, 30, 40, 50]
  ↓  ↓  ↓  ↓  ↓                          ↓   ↓   ↓   ↓   ↓
 1×10 2×10 3×10 4×10 5×10              Each multiplied by 10
```

**Comparison with Imperative Loop:**

```python
# Imperative approach (verbose, error-prone)
numbers = [1, 2, 3, 4, 5]
result = []
for x in numbers:
    result.append(x * 10)
# 5 lines of code

# Functional approach (concise, declarative)
result = list(map(lambda x: x * 10, [1, 2, 3, 4, 5]))
# 1 line of code

# Even cleaner with list comprehension
result = [x * 10 for x in [1, 2, 3, 4, 5]]
# 1 line, very readable
```

**Why Map is Superior:**

| Aspect | Loop | Map |
|--------|------|-----|
| **Code Length** | 5+ lines | 1 line |
| **Intent** | Hidden in loop mechanics | Explicit (transform all) |
| **Off-by-one errors** | Possible | Impossible |
| **Composability** | Difficult | Easy (chain multiple maps) |
| **Optimization** | Manual | Compiler-optimizable |
| **Immutability** | Requires new list | Guaranteed new list |

**Advanced Example: Chaining Multiple Operations**

```python
# Combine map with filter
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Get even numbers, multiply by 10
result = list(map(lambda x: x * 10, filter(lambda x: x % 2 == 0, numbers)))
# Output: [20, 40, 60, 80, 100]

# Flow diagram:
# [1..10] → filter(even) → [2,4,6,8,10] → map(*10) → [20,40,60,80,100]
```

**Key Principles:**

1. **Declarative:** Express what transformation to apply, not how
2. **Pure Function:** Lambda has no side effects
3. **Immutability:** Original list unchanged
4. **Composability:** Can chain operations elegantly

**Takeaway:** Map transforms collections functionally, reducing boilerplate, eliminating errors, and expressing programmer intent clearly.

## Q3: Referential Transparency (Analyze) [8 Marks]

**Question:** Analyze why a function that relies on a global 'User_Login_Count' variable violates referential transparency and explain how this affects the reliability of the program.

### COMPREHENSIVE ANSWER:

**What is Referential Transparency?**

A function has referential transparency if:
- It always returns the same output for identical inputs
- It has no observable side effects
- Its result can replace the function call

**Example of Referential Transparency Violation:**

```python
# VIOLATES referential transparency
User_Login_Count = 0

def track_login(user_id):
    global User_Login_Count
    User_Login_Count += 1  # SIDE EFFECT: modifies global state
    return f"User {user_id} logged in. Total logins: {User_Login_Count}"

# Problem: Same input, different outputs
result1 = track_login(101)  # Returns: "User 101 logged in. Total logins: 1"
result2 = track_login(101)  # Returns: "User 101 logged in. Total logins: 2" ← DIFFERENT!
# Same input (user_id=101), but different output!
```

**Why Global Variables Break Referential Transparency:**

```
Function Behavior Timeline:
─────────────────────────────────────────
Time T1: User_Login_Count = 5
         track_login(101) → "Total logins: 6"

Time T2: User_Login_Count = 50  (changed externally)
         track_login(101) → "Total logins: 51"  ← SAME input, DIFFERENT output!

This violates referential transparency!
```

**Impact on Program Reliability:**

1. **Testing Nightmare**
   ```python
   # Test 1 passes
   User_Login_Count = 0
   assert track_login(101) == "... Total logins: 1"
   
   # Same test fails in different context
   User_Login_Count = 100  # Different initial state
   assert track_login(101) == "... Total logins: 1"  # FAILS!
   ```

2. **Unpredictable Behavior**
   - Function output depends on execution history
   - Cannot reason about behavior in isolation
   - Behavior changes based on unrelated code

3. **Concurrent Programming Hazards**
   ```
   Thread A: User_Login_Count = 10
             track_login(101) → reads count, increments to 11
   
   Thread B: (at same time)
             track_login(102) → reads count (race condition!)
   
   Result: Inconsistent state, lost updates
   ```

4. **Debugging Difficulty**
   - Bug may appear only in specific execution orders
   - Difficult to reproduce consistently
   - Stack trace doesn't reveal true issue

5. **Compiler Optimization Impossible**
   ```
   result1 = track_login(101)
   result2 = track_login(101)
   
   // Compiler cannot optimize to:
   // result1 = result2 = track_login(101)  // WRONG! Would break behavior
   // Because outputs differ due to global state change
   ```

**The Referential Transparency Table:**

| Property | Referentially Transparent | Global State Dependent |
|----------|--------------------------|------------------------|
| **Same Input** | Always same output | Output varies |
| **Side Effects** | None | Modifies global state |
| **Testing** | Easy, reproducible | Complex, context-dependent |
| **Concurrency** | Safe | Requires synchronization |
| **Optimization** | Compiler can cache/reorder | Cannot optimize |
| **Reasoning** | Mathematically provable | Informal analysis only |

**Solution: Restore Referential Transparency**

```python
# CORRECT: Referentially transparent
def track_login(user_id, login_count):
    # All inputs as parameters
    new_count = login_count + 1
    message = f"User {user_id} logged in. Total logins: {new_count}"
    return message, new_count  # Return both result and new state

# Usage
count = 0
msg1, count = track_login(101, count)  # count=0 → new_count=1
msg2, count = track_login(101, count)  # count=1 → new_count=2
# Explicit state threading, no hidden dependencies!
```

**Key Takeaway:** Referential transparency is essential for reliable, testable, maintainable code. Global state breaks this guarantee and introduces unpredictability and concurrency hazards.

## Q4: Tail Recursion (Apply) [8 Marks]

**Question:** Rewrite a standard recursive function for calculating the sum of first n integers into a tail-recursive version using a 'helper' function to ensure it uses only one activation record.

### COMPREHENSIVE ANSWER:

**Understanding Recursion vs Tail Recursion:**

**Standard Recursion Problem:**

```python
# STANDARD RECURSION: O(n) stack space
def sum_standard(n):
    if n == 0:
        return 0
    else:
        return n + sum_standard(n - 1)  # More computation after recursive call

# Execution for sum_standard(5):
# sum_standard(5) = 5 + sum_standard(4)
#                 = 5 + (4 + sum_standard(3))
#                 = 5 + (4 + (3 + sum_standard(2)))
#                 = 5 + (4 + (3 + (2 + sum_standard(1))))
#                 = 5 + (4 + (3 + (2 + (1 + sum_standard(0)))))
#                 = 5 + (4 + (3 + (2 + (1 + 0))))
#                 = 15

# Stack grows to depth 5: [call to sum_standard(5), call to sum_standard(4), ...]
```

**Stack Diagram: Standard Recursion**

```
Stack Growth (Standard Recursion):

sum_standard(5)  ─────────┐
  sum_standard(4) ────┐   │
    sum_standard(3) ──┤   │ Maximum depth = n
      sum_standard(2)─┤   │ O(n) space
        sum_standard(1)┤   │
          sum_standard(0)┤ │ (0 returned here)
        (compute 1+0)←─┘   │ Then unwind and compute
      (compute 2+1)←───────┤
    (compute 3+3)←─────────┤
  (compute 4+6)←───────────┤
(compute 5+10)←────────────┘ Finally: result=15
```

**Tail-Recursive Solution with Accumulator:**

```python
# TAIL RECURSIVE: O(1) stack space (with TCO)
def sum_tail_recursive(n, accumulator=0):
    if n == 0:
        return accumulator  # Return accumulated result
    else:
        # Recursive call is LAST operation (no computation after it)
        return sum_tail_recursive(n - 1, accumulator + n)

# Execution for sum_tail_recursive(5):
# sum_tail_recursive(5, 0)   → sum_tail_recursive(4, 5)
# sum_tail_recursive(4, 5)   → sum_tail_recursive(3, 9)
# sum_tail_recursive(3, 9)   → sum_tail_recursive(2, 12)
# sum_tail_recursive(2, 12)  → sum_tail_recursive(1, 14)
# sum_tail_recursive(1, 14)  → sum_tail_recursive(0, 15)
# sum_tail_recursive(0, 15)  → 15  (base case, return accumulator)
```

**Stack Diagram: Tail Recursion with TCO**

```
Tail Recursion (with Tail Call Optimization):

Call: sum_tail_recursive(5, 0) → acc = 0
      │
      └─ Reuse frame → sum_tail_recursive(4, 5) → acc = 5
                      │
                      └─ Reuse frame → sum_tail_recursive(3, 9) → acc = 9
                                      │
                                      └─ Reuse frame → sum_tail_recursive(2, 12) → acc = 12
                                                      │
                                                      └─ Reuse frame → ... → 15

Stack depth = 1 (frame reused)
Space complexity = O(1)  ✓
```

**Key Difference: Tail Call Optimization (TCO)**

```
Standard Recursion:
  return n + sum_standard(n-1)  ← Addition happens AFTER recursive call
  Need to keep current frame to store n, wait for recursive result
  → New frame created for each call

Tail Recursion:
  return sum_tail_recursive(n-1, acc+n)  ← Recursive call is LAST operation
  Current frame not needed after call returns (nothing to compute)
  Compiler can REUSE current frame for next call
  → Only 1 frame needed (TCO magic!)
```

**Comparison Table:**

| Aspect | Standard | Tail Recursive |
|--------|----------|----------------|
| **Space Complexity** | O(n) | O(1) with TCO |
| **Recursive Call Position** | Middle of expression | Last operation |
| **Stack Frames** | n frames accumulated | 1 frame reused |
| **Stack Overflow Risk** | High for large n | None (constant) |
| **Accumulator Pattern** | Not used | Parameter carries state |
| **Post-Recursion Compute** | Required | None |

**Scheme Implementation (Guaranteed TCO):**

```scheme
;;  Tail-recursive in Scheme (TCO guaranteed)
(define (sum-tail n)
  (define (helper n acc)
    (if (= n 0)
        acc
        (helper (- n 1) (+ acc n))))  ;; Tail call
  (helper n 0))

(sum-tail 5)  ;; → 15
;; Uses O(1) stack space even for large n
```

**Critical Insight:**

The **accumulator parameter** is the key: it carries the partial result through each recursive call. This transforms post-order computation (standard recursion) into in-order computation (tail recursion), enabling compiler optimization.

**Takeaway:** Tail recursion with accumulators achieves the efficiency of loops while maintaining functional purity and readability.

## Q5: Currying (Apply) [8 Marks]

**Question:** Given a general addition function add(x, y), demonstrate currying by creating a specialized new function add_fiveYes that always adds 5 to any input it receives.

### COMPREHENSIVE ANSWER:

**What is Currying?**

Currying transforms a function taking multiple parameters into a sequence of functions, each taking a single parameter.

```
Mathematical Transformation:

Standard:  f(x, y) → Z
Curried:   f(x) → (y → Z)

Example:
add(5, 3) → 8         (standard)
add(5)(3) → 8         (curried)
```

**Standard Addition Function:**

```python
# Regular binary addition
def add(x, y):
    return x + y

result = add(5, 3)  # Returns 8
```

**Creating a Curried Version:**

```python
# CURRIED addition function
def curry_add(x):
    def inner_add(y):
        return x + y
    return inner_add

# Usage:
add_5 = curry_add(5)           # Bind first parameter to 5
result = add_5(3)              # Supply second parameter
# Result: 8

# Or chain directly:
result = curry_add(5)(3)       # Same result
```

**Creating Specialized Functions (add_fiveYes):**

```python
# Using currying to create specialized function
def curry_add(x):
    def inner_add(y):
        return x + y
    return inner_add

# Create specialized functions by partial application
add_five = curry_add(5)        # add_five(y) = 5 + y
add_ten = curry_add(10)        # add_ten(y) = 10 + y
add_hundred = curry_add(100)   # add_hundred(y) = 100 + y

# Usage:
print(add_five(3))             # → 8
print(add_five(7))             # → 12
print(add_ten(5))              # → 15
print(add_hundred(50))         # → 150
```

**Visualization: Currying Process**

```
Standard Function:
    add(x, y)  [takes 2 parameters at once]

Curried Function:
    add(x)     [takes 1 parameter]
    │
    └─→ returns function: inner_add
           inner_add(y)  [takes 1 parameter]
           │
           └─→ returns: x + y (result)

Example: curry_add(5)
    │
    └─→ returns add_five function
           add_five(3)
           │
           └─→ returns: 8
```

**Flow Diagram: Creating add_fiveYes**

```
Step 1: Define curry_add
        curry_add = λx.λy.(x+y)

Step 2: Partially apply with 5
        add_fiveYes = curry_add(5)
                    = λy.(5+y)

Step 3: Use add_fiveYes
        add_fiveYes(2)  =  5 + 2  =  7
        add_fiveYes(10) =  5 + 10 =  15
        add_fiveYes(x)  =  5 + x
```

**Currying with Lambda (Python):**

```python
# Concise curried version using lambda
curry_add = lambda x: lambda y: x + y

# Create specialized function
add_five = curry_add(5)

# Usage
print(add_five(3))  # → 8
```

**Real-World Use Case: Configuration Functions**

```python
# Database connection factory using currying
def database_connection(host):
    def query(sql):
        return f"Querying {host}: {sql}"
    return query

# Create specialized connections
query_prod = database_connection("prod.example.com")
query_dev = database_connection("dev.example.com")

# Usage
print(query_prod("SELECT * FROM users"))
# → "Querying prod.example.com: SELECT * FROM users"
```

**Comparison: Currying vs Multi-Parameter**

| Aspect | Multi-Parameter | Curried |
|--------|-----------------|----------|
| **Parameters** | All at once | One at a time |
| **Specialization** | Not possible | Easy (partial application) |
| **Reusability** | Generic only | Create many specialized versions |
| **Flexibility** | Fixed arity | Variable application |
| **Function Factory** | No | Yes (create specialized functions) |

**Key Advantages:**

1. **Function Factories:** Create many related functions from one generic
2. **Composition:** Easier to compose curried functions
3. **Partial Application:** Fix parameters incrementally
4. **Theoretical Foundation:** Aligns with lambda calculus

**Takeaway:** Currying enables powerful abstractions by transforming multi-parameter functions into sequences of unary functions, enabling specialization, reuse, and composition.

## Q6: List Comprehensions (Apply) [8 Marks]

**Question:** Use a list comprehension in Haskell or Python to generate a list of the squares of all even numbers between 1 and 30.

### COMPREHENSIVE ANSWER:

**What are List Comprehensions?**

List comprehensions provide a concise, declarative notation for constructing lists. They combine filtering, transformation, and collection in a single expression.

**Mathematical Foundation:**

```
Set-builder notation (mathematics):
  S = { n² | n ∈ [1,30], n is even }
  Read as: "the set of n² where n is in [1,30] and n is even"

List comprehension (programming):
  Direct translation of mathematical notation
```

**Python Implementation:**

```python
# Squares of even numbers between 1 and 30
result = [x**2 for x in range(1, 31) if x % 2 == 0]

# Result: [4, 16, 36, 64, 100, 144, 196, 256, 324, 400, 484, 576, 676, 784, 900]

# Breaking it down:
# [x**2 for x in range(1, 31) if x % 2 == 0]
#  ^^^^     ^^^^^^^^^^^^^^^     ^^^^^^^^^^^^^  ^
#  |        |                   |              |
#  |        |                   |              └─ end bracket
#  |        |                   └─ filter condition (select even)
#  |        └─ source (1 to 30)
#  └─ transformation (square)
```

**Haskell Implementation:**

```haskell
-- Squares of even numbers between 1 and 30
[x^2 | x <- [1..30], even x]

-- Breaking it down:
-- [x^2 | x <- [1..30], even x]
--  ^^^^   ^^^^^^^^^^^  ^^^^^^
--  |      |            |
--  |      |            └─ filter condition
--  |      └─ source (1 to 30)
--  └─ transformation (square)

-- Result: [4,16,36,64,100,144,196,256,324,400,484,576,676,784,900]
```

**Component Breakdown:**

```
LIST COMPREHENSION COMPONENTS
═══════════════════════════════════

1. TRANSFORMATION: x**2
   └─ What to do with each element
   └─ Applied to elements passing filter

2. SOURCE: x in range(1, 31)
   └─ Where to get elements
   └─ Iteration variable: x
   └─ Collection: 1 to 30

3. FILTER: if x % 2 == 0
   └─ Condition for inclusion
   └─ Only even numbers (x % 2 == 0)
   └─ Optional (may be omitted if no filtering needed)
```

**Step-by-Step Execution:**

```
Input Range: [1, 2, 3, 4, 5, 6, ..., 28, 29, 30]

Filter (keep only even):
  1: 1 % 2 = 1 ✗ (odd, exclude)
  2: 2 % 2 = 0 ✓ (even, include)
  3: 3 % 2 = 1 ✗ (odd, exclude)
  4: 4 % 2 = 0 ✓ (even, include)
  ...
  30: 30 % 2 = 0 ✓ (even, include)

Filtered: [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30]

Transform (square each):
  2² = 4
  4² = 16
  6² = 36
  8² = 64
  10² = 100
  ...
  30² = 900

Result: [4, 16, 36, 64, 100, 144, 196, 256, 324, 400, 484, 576, 676, 784, 900]
```

**Comparison: Imperative vs Declarative**

```python
# IMPERATIVE (how to compute)
result = []
for x in range(1, 31):
    if x % 2 == 0:
        result.append(x ** 2)

# 4 lines of code
# Error-prone: forgot .append()? Result empty. Wrong range? Bugs hard to spot.

# DECLARATIVE (what to compute)
result = [x**2 for x in range(1, 31) if x % 2 == 0]

# 1 line of code
# Intent is clear: "squares of even numbers"
# No off-by-one errors, no forgotten operations
```

**Advanced: Nested List Comprehensions**

```python
# Example: Cartesian product of even numbers
pairs = [(x, y) for x in range(2, 6, 2) for y in range(2, 6, 2)]
# Equivalent to nested loops:
# for x in [2, 4]:
#     for y in [2, 4]:
#         pairs.append((x, y))
# Result: [(2,2), (2,4), (4,2), (4,4)]
```

**Benefits of List Comprehensions:**

| Benefit | Description |
|---------|----------|
| **Conciseness** | One line vs. multiple loops |
| **Clarity** | Intent explicit in syntax |
| **Safety** | No off-by-one errors |
| **Efficiency** | Compiler can optimize |
| **Immutability** | Creates new list, doesn't modify original |
| **Composability** | Easy to combine multiple comprehensions |
| **Readability** | Close to mathematical notation |

**Takeaway:** List comprehensions are powerful abstractions for list processing, combining clarity with efficiency while maintaining functional programming principles.

## Q7: Lazy Evaluation (Analyze) [8 Marks]

**Question:** Explain a scenario where lazy evaluation allows a program to process an infinite sequence of prime numbers to find the first one larger than 1,000 without crashing.

### COMPREHENSIVE ANSWER:

**What is Lazy Evaluation?**

Lazy evaluation defers computation until results are actually needed. Values are computed on-demand rather than eagerly upon definition.

**The Problem with Eager Evaluation:**

```python
# EAGER EVALUATION (Python default)
# Attempts to compute all primes immediately

def generate_all_primes():  # Impossible!
    primes = []
    n = 2
    while True:  # Infinite loop
        if is_prime(n):
            primes.append(n)  # Memory grows infinitely
        n += 1
    return primes  # Never returns!

# Result: Program hangs, memory exhausted → CRASH
```

**Lazy Evaluation Solution:**

```python
# LAZY EVALUATION (using generators)
def lazy_primes():
    """Generate primes on-demand, only when requested"""
    n = 2
    while True:
        if is_prime(n):
            yield n  # Don't compute all at once, yield one at a time
        n += 1

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

# Find first prime > 1000
prime_gen = lazy_primes()
for prime in prime_gen:
    if prime > 1000:
        print(f"First prime > 1000: {prime}")  # Output: 1009
        break  # Stop generating after finding first qualifying prime
```

**Memory Usage Comparison:**

```
EAGER EVALUATION:
┌─────────────────────────────────────────────┐
│ Compute ALL primes:                         │
│ [2, 3, 5, 7, 11, 13, ..., 997, 1009, ...]  │
│ Memory needed: Infinite (program crashes)   │
└─────────────────────────────────────────────┘

LAZY EVALUATION:
┌────────────────────────────────────┐
│ Compute primes ON-DEMAND:          │
│                                    │
│ Prime 1: 2     (in memory)         │
│  → 2 > 1000? No                    │
│  → Request next prime              │
│ Prime 2: 3     (in memory)         │
│  → 3 > 1000? No                    │
│  → Request next prime              │
│ ...                                │
│ Prime N: 1009  (in memory)         │
│  → 1009 > 1000? Yes                │
│  → Stop! (no more computation)     │
│                                    │
│ Memory needed: Constant (one prime)│
└────────────────────────────────────┘
```

**Key Insight: Lazy Generators**

```
Generator Definition ≠ Computation

Define generator:
  prime_gen = lazy_primes()  ← Just creates generator object, NO computation yet

Request value from generator:
  prime_gen.__next__()  ← NOW computation happens, one value generated
  prime_gen.__next__()  ← Request again → compute next value
  prime_gen.__next__()  ← Request again → compute next value
  ...
  (stop requesting) → Computation stops, no wasted resources
```

**Execution Timeline:**

```
Time T1: Create generator
        prime_gen = lazy_primes()
        Action: [Generator object created, NO code executed]

Time T2: First prime needed (> 1000 check)
        Request: prime_gen.__next__()
        Action: [Compute 2, yield 2]
        Result: 2, Memory: 2

Time T3: Check if 2 > 1000? No, request next
        Request: prime_gen.__next__()
        Action: [Compute 3, yield 3]
        Result: 3, Memory: 3 (2 discarded)

... (many iterations) ...

Time Tn: Check if 1009 > 1000? Yes!
        Result: FOUND! First prime > 1000 = 1009
        Stop iteration
        Action: [No more computation, generator abandoned]
```

**Haskell Example (Lazy by Default):**

```haskell
-- Lazy evaluation is default in Haskell
infinite_primes = [p | p <- [2..], isPrime p]

-- Find first prime > 1000
result = head [p | p <- infinite_primes, p > 1000]

-- [2..] is truly infinite, but computation stops after finding first prime > 1000
-- No crash, finite memory!
```

**Why This Doesn't Crash:**

| Aspect | Eager | Lazy |
|--------|-------|------|
| **Infinite Sequence** | Crashes (tries to compute all) | Works (computes on-demand) |
| **Memory Usage** | Infinite | Constant |
| **Computation Time** | All computation always | Only needed computation |
| **Program Termination** | Hangs | Completes normally |
| **Resource Efficiency** | Wasteful | Optimal |

**Practical Benefits:**

1. **Process Infinite Sequences:** Work with mathematically infinite data
2. **Optimize Computation:** Only compute what's needed
3. **Improve Performance:** Avoid unnecessary work
4. **Enable Modularity:** Decouple data generation from consumption

**Trade-offs:**

✓ Enables infinite sequences and optimization  
✗ Performance prediction harder (when does computation happen?)  
✗ Surprising behavior for imperative programmers  
✗ Debugging more complex  

**Takeaway:** Lazy evaluation enables elegant handling of infinite sequences by deferring computation until needed, using constant memory while maintaining program correctness.

## Q8: First-Class Functions (Apply) [8 Marks]

**Question:** Show an example where a 'tax_calculator' function is passed as a parameter to a 'process_invoice' function to compute different tax rates dynamically.

### COMPREHENSIVE ANSWER:

**What are First-Class Functions?**

First-class functions are:
- Assignable to variables
- Passable as function parameters
- Returnable from functions
- Storable in data structures
- Treated like any other value

**The Problem: Hardcoded Tax Calculation**

```python
# INFLEXIBLE: Tax hardcoded, cannot change
def process_invoice_bad(invoice):
    subtotal = invoice['amount']
    tax = subtotal * 0.10  # 10% tax hardcoded
    total = subtotal + tax
    return {'subtotal': subtotal, 'tax': tax, 'total': total}

# Problem: Cannot use different tax rates for different regions
# Must create separate functions for each tax regime
```

**The Solution: Pass Tax Calculator Function**

```python
# FLEXIBLE: Tax calculator passed as parameter
def process_invoice(invoice, tax_calculator):
    """
    Process invoice with flexible tax calculation
    
    Args:
        invoice: Dictionary with 'amount' key
        tax_calculator: Function(subtotal) -> tax_amount
    """
    subtotal = invoice['amount']
    tax = tax_calculator(subtotal)  # Delegate to provided function
    total = subtotal + tax
    return {
        'subtotal': subtotal,
        'tax': tax,
        'total': total
    }

# Define different tax calculators
def sales_tax_10_percent(subtotal):
    return subtotal * 0.10

def sales_tax_20_percent(subtotal):
    return subtotal * 0.20

def vat_calculator(subtotal):
    return subtotal * 0.15

def no_tax(subtotal):
    return 0

# Usage: Pass different tax calculator functions
invoice = {'amount': 100}

# US Tax (10%)
result_us = process_invoice(invoice, sales_tax_10_percent)
print(result_us)
# Output: {'subtotal': 100, 'tax': 10, 'total': 110}

# EU Tax (20%)
result_eu = process_invoice(invoice, sales_tax_20_percent)
print(result_eu)
# Output: {'subtotal': 100, 'tax': 20, 'total': 120}

# VAT
result_vat = process_invoice(invoice, vat_calculator)
print(result_vat)
# Output: {'subtotal': 100, 'tax': 15, 'total': 115}

# Tax-free
result_free = process_invoice(invoice, no_tax)
print(result_free)
# Output: {'subtotal': 100, 'tax': 0, 'total': 100}
```

**Architecture Diagram: Strategy Pattern**

```
┌──────────────────────────────────────────────────────┐
│ process_invoice(invoice, tax_calculator)             │
│                                                       │
│  Accepts:                                            │
│  - invoice: {amount: 100}                            │
│  - tax_calculator: function reference                │
│                                                       │
│  Delegates: tax = tax_calculator(subtotal)           │
│                                                       │
│  Returns: {subtotal, tax, total}                     │
└──────────────────────────────────────────────────────┘
                          ↑
                          │
        ┌─────────────────┼─────────────────┐
        │                 │                 │
   ┌────┴─────┐      ┌───┴────┐      ┌────┴─────┐
   │ tax_10%  │      │ tax_20%│      │ vat_15%  │
   │ function │      │function│      │ function │
   └──────────┘      └────────┘      └──────────┘

Same invoice processor works with ANY tax strategy!
```

**Using Lambda Functions for Brevity:**

```python
# Lambda functions avoid defining separate functions
processed_1 = process_invoice(invoice, lambda x: x * 0.10)
processed_2 = process_invoice(invoice, lambda x: x * 0.20)
processed_3 = process_invoice(invoice, lambda x: x * 0.15)
```

**Advanced: Tax Composition (Combine Strategies)**

```python
# Combine multiple tax strategies
def combined_tax_calculator(subtotal):
    """Progressive tax: base tax + luxury tax"""
    base_tax = subtotal * 0.10
    if subtotal > 1000:
        luxury_tax = subtotal * 0.05  # Extra 5% for large purchases
        return base_tax + luxury_tax
    return base_tax

# Use composed calculator
result = process_invoice({'amount': 5000}, combined_tax_calculator)
# Output: {'subtotal': 5000, 'tax': 750, 'total': 5750}
# Calculation: (5000 * 0.10) + (5000 * 0.05) = 750
```

**Design Benefits: Strategy Pattern**

| Aspect | Without First-Class Functions | With First-Class Functions |
|--------|-------------------------------|----------------------------|
| **Flexibility** | Hardcoded, inflexible | Dynamic, pluggable |
| **Extensibility** | Must modify existing code | Add new functions without changing process_invoice |
| **Reusability** | Cannot reuse logic | Tax calculators reusable |
| **Testability** | Hard to test variations | Easy: pass mock calculators |
| **Maintainability** | Scattered logic | Centralized |
| **Code Coupling** | Tight (tax logic in processor) | Loose (tax logic separate) |

**Real-World Scenario: Multi-Region Processing**

```python
# Configuration: map regions to tax calculators
TAX_STRATEGIES = {
    'US': lambda x: x * 0.10,
    'EU': lambda x: x * 0.20,
    'UK': lambda x: x * 0.20,
    'INDIA': lambda x: x * 0.18,
    'CANADA': lambda x: x * 0.15,
}

def process_invoice_with_region(invoice, region):
    tax_calculator = TAX_STRATEGIES[region]
    return process_invoice(invoice, tax_calculator)

# Usage
for region in ['US', 'EU', 'INDIA']:
    result = process_invoice_with_region({'amount': 100}, region)
    print(f"{region}: Total = {result['total']}")

# Output:
# US: Total = 110
# EU: Total = 120
# INDIA: Total = 118
```

**Takeaway:** First-class functions enable the Strategy pattern, allowing algorithms (tax calculators) to be selected dynamically at runtime, promoting flexibility, reusability, and loose coupling.

## Q9: Immutability (Analyze) [8 Marks]

**Question:** In a functional paradigm where data is immutable, analyze how a program 'updates' a specific pixel's color in a large image array without changing the original data.

### COMPREHENSIVE ANSWER:

**What is Immutability?**

Immutability means once data is created, it cannot be modified. "Updates" create new data structures rather than modifying existing ones.

**The Challenge: Large Image Arrays**

```
Problem: 4K Image = 3840 × 2160 pixels = 8,294,400 pixels

Naive Immutable Approach:
┌─────────────────────────────────────────────┐
│ Full Copy Strategy                          │
│                                             │
│ 1. Copy entire 8M pixel array → O(n) time  │
│ 2. Modify one pixel in copy → O(1) time    │
│ 3. Original unchanged → O(1) time          │
│                                             │
│ Cost: ~250MB for image + ~250MB for copy   │
│ Time: Copy operation significant!           │
│ ✗ Impractical for frequent updates         │
└─────────────────────────────────────────────┘
```

**Smart Solution: Persistent Data Structures**

Persistent data structures use **structural sharing** to avoid full copies.

```
┌─────────────────────────────────────────────────────┐
│ Structural Sharing Strategy                         │
│                                                     │
│ Original Image:                                     │
│   Image Tree                                        │
│   ├─ Node A (pixels 1-1M)                          │
│   ├─ Node B (pixels 1M-2M)                         │
│   │  ├─ SubNode B1 (pixels 1M-500K)                │
│   │  ├─ SubNode B2 (pixels 500K-2M) ← contains target pixel
│   │  └─ ...                                         │
│   └─ Node C (pixels 2M-8M)                         │
│                                                     │
│ Updated Image:                                      │
│   Shares: Node A, Node C (unmodified)              │
│   Shares: SubNode B1 (unmodified)                  │
│   Creates: New SubNode B2' with pixel modified    │
│   Creates: New Node B' containing B1, B2'         │
│   Creates: New Root'                              │
│                                                     │
│ Result:                                             │
│  - Original image still exists and unchanged       │
│  - New image shares 95%+ of original structure     │
│  - Memory: Only ~5% extra for modified path       │
│  - Time: O(log n) for tree operations            │
└─────────────────────────────────────────────────────┘
```

**Visual Representation: Tree-Based Image**

```
Before Update:
         Root
        /  |  \
       A   B   C
          /|
        B1 B2 B3

After Update (pixel in B2 changed):
         Root                Root'
        /  |  \              /  |  \
       A   B   C   ──→      A   B'  C    (shared!)
          /|\              /|\
        B1 B2 B3          B1 B2' B3  (B2' = modified)

✓ A, C, B1, B3 shared between both versions
✓ Only B2' is new (plus parent nodes up to root)
✓ Original B2 still exists in original image
```

**Python Example: Simple Pixel Update**

```python
# Immutable pixel update (conceptual)
from collections import namedtuple

Pixel = namedtuple('Pixel', ['r', 'g', 'b'])
ImageNode = namedtuple('ImageNode', ['top_left', 'top_right', 'bottom_left', 'bottom_right'])

def update_pixel(image_node, x, y, new_color, depth=0):
    """
    Update pixel at (x, y) to new_color
    Returns new image with pixel updated (original unchanged)
    """
    if depth == MAX_DEPTH:  # Leaf node
        return new_color
    
    # Determine which quadrant contains target pixel
    mid_x, mid_y = calculate_midpoint(depth)
    
    if x < mid_x and y < mid_y:
        # Top-left quadrant
        new_tl = update_pixel(image_node.top_left, x, y, new_color, depth+1)
        return ImageNode(new_tl, image_node.top_right, image_node.bottom_left, image_node.bottom_right)
        # ↑ Shares top_right, bottom_left, bottom_right!
    # ... similar for other quadrants ...

# Usage
original_image = build_image(4096, 4096)
modified_image = update_pixel(original_image, 100, 200, Pixel(255, 0, 0))

# original_image UNCHANGED
# modified_image has new pixel
# Both share most structure
```

**Memory Impact Analysis**

```
┌────────────────────────────────────────────┐
│ Memory Usage for 4K Image Update           │
│                                            │
│ Full Copy Strategy:                        │
│   Original:      250 MB                    │
│   Copy:          250 MB                    │
│   Total:         500 MB  ✗ Doubles memory │
│                                            │
│ Persistent Structure Strategy:             │
│   Original:      250 MB                    │
│   Modified:      250 MB (mostly shared)    │
│   Extra:         ~5 MB (new path nodes)    │
│   Total:         ~255 MB  ✓ Minimal extra │
│                                            │
│ Space Efficiency: O(log n) vs O(n)        │
│ Time Efficiency: O(log n) vs O(n)         │
└────────────────────────────────────────────┘
```

**Key Benefits of Immutability with Structural Sharing:**

| Benefit | Description |
|---------|-------------|
| **Version History** | All previous versions accessible without overhead |
| **Concurrency** | Multiple threads safely access different versions |
| **Undo/Redo** | Simply switch between versions (no complex undo stack) |
| **Debugging** | Inspect previous states without copying |
| **Parallelism** | No locks needed for read access |
| **Predictability** | Data never changes unexpectedly |

**Implementation in Clojure:**

```clojure
;; Clojure uses persistent data structures by default
(def original-image (create-image 4096 4096))

;; Update pixel at (100, 200)
(def modified-image (assoc-pixel original-image 100 200 [255 0 0]))

;; Both images accessible, share structure automatically
(identical? original-image modified-image)  ; => false (different object)
(get-pixel original-image 100 200)           ; => [0 0 0] (unchanged)
(get-pixel modified-image 100 200)           ; => [255 0 0] (updated)

;; Memory efficient: Clojure shares ~95% of structure
```

**Comparison Table:**

| Approach | Copy Overhead | Memory | Time | Immutability |
|----------|---------------|--------|------|---------------|
| Mutable in-place | None | O(1) | O(1) | ✗ Lost history |
| Full copy | O(n) | 2n | O(n) | ✓ But wasteful |
| Persistent structure | O(log n) | 1.05n | O(log n) | ✓ Efficient |

**Takeaway:** Persistent data structures enable immutability without prohibitive overhead by using structural sharing, creating new versions that efficiently reuse unchanged portions of the original structure.

## Q10: Monads (Apply - Intro Level) [8 Marks]

**Question:** Describe how a Monad can be used in a purely functional language like Haskell to ensure that a 'Read Input' action happens strictly before a 'Write Output' action.

### COMPREHENSIVE ANSWER:

**What are Monads?**

Monads are abstract structures that:
- Encapsulate computations with shared behavior
- Manage side effects in pure functional languages
- Preserve sequencing of operations
- Enable composition of effectful computations

**The Pure Functional Problem:**

```
┌──────────────────────────────────────────────────┐
│ Haskell: Purely Functional                       │
│                                                  │
│ - All functions deterministic (no side effects) │
│ - Same input always produces same output        │
│ - No I/O, no mutation, no randomness            │
│                                                  │
│ ✓ Great for correctness                         │
│ ✗ How do we perform I/O (which inherently has  │
│   side effects)?                                │
│                                                  │
│ Solution: Monads!                               │
│ Encapsulate I/O as pure computations           │
└──────────────────────────────────────────────────┘
```

**The IO Monad: Sequencing Actions**

```haskell
-- Haskell: Simple I/O using IO Monad

-- Read and Write separately (NO sequencing)
readInput :: IO String
readInput = getLine

writeOutput :: String -> IO ()
writeOutput message = putStrLn message

-- Problem: No guarantee of execution order
-- Solution: Use Monad's bind operator (>>=)

-- Correct: Sequence operations using bind (>>=)
mainProgram :: IO ()
mainProgram = 
  readInput >>= (\userInput ->
    writeOutput ("You entered: " ++ userInput)
  )

-- Reads: "bind readInput to writeOutput"
-- Means: 1. Execute readInput
--        2. Pass result to lambda
--        3. Execute writeOutput with that result
```

**Monad Sequencing Diagram:**

```
┌─────────────────────────────────────────────┐
│ Monad Sequencing with >>= (bind)            │
│                                             │
│ readInput >>= (\line1 ->
│   writeOutput line1 >>= (\_ ->
│     readInput >>= (\line2 ->
│       writeOutput (line1 ++ line2)
│     )
│   )
│ )
│                                             │
│ Execution Flow:                             │
│                                             │
│ 1. Execute readInput  ┐                    │
│    └─→ User types: "Hello" ┐              │
│                            │              │
│ 2. Pass to lambda, execute writeOutput    │
│    Prints: "You entered: Hello" ┐         │
│                                 │         │
│ 3. Execute readInput again       │         │
│    └─→ User types: "World" ┐    │         │
│                            │    │         │
│ 4. Pass to lambda, execute writeOutput    │
│    Prints: "HelloWorld"                   │
│                                             │
│ ✓ Strict ordering guaranteed by >>= operator
│ ✓ No I/O happens until explicitly sequenced
│ ✓ Program remains mathematically pure     │
└─────────────────────────────────────────────┘
```

**Detailed Example: Read, Process, Write**

```haskell
-- Example: Read number, double it, write result

process_number :: IO ()
process_number = 
  putStrLn "Enter a number:" >>= \_ ->
  getLine >>= \input ->
  let number = read input :: Int
      result = number * 2
  in
  putStrLn ("Double of " ++ input ++ " is " ++ show result) >>= \_ ->
  putStrLn "Done"

-- Breaking it down:
-- putStrLn "Enter a number:"  : Print prompt
--   >>= \_ ->               : Then
-- getLine                     : Read line from input
--   >>= \input ->          : Pass to lambda as 'input'
-- let ... in                  : Compute double
--   putStrLn (...)           : Print result
--     >>= \_ ->            : Then
-- putStrLn "Done"            : Print done message

-- Execution:
-- Step 1: putStrLn "Enter a number:" → Prints to stdout
-- Step 2: getLine → Waits for user input
-- Step 3: Lambda receives input, computes double
-- Step 4: putStrLn result → Prints computation result
-- Step 5: putStrLn "Done" → Prints completion message

-- KEY: No ambiguity about execution order!
```

**Monad Laws Ensure Correctness**

```
┌─────────────────────────────────────────────────┐
│ Three Laws of Monads                            │
│                                                 │
│ 1. LEFT IDENTITY (return x >>= f = f x)        │
│    Wrapping value and binding equals           │
│    applying function directly                   │
│                                                 │
│ 2. RIGHT IDENTITY (m >>= return = m)           │
│    Binding with return is identity             │
│                                                 │
│ 3. ASSOCIATIVITY ((m >>= f) >>= g =            │
│                   m >>= (\x -> f x >>= g))     │
│    Order of binding doesn't matter             │
│                                                 │
│ These laws ensure monadic composition is sound │
└─────────────────────────────────────────────────┘
```

**The Trick: Monads Don't Actually "Do" I/O**

```
The Program is Pure:

IO ()
├─ Represents: description of I/O actions
├─ Not actual I/O (no side effects yet)
├─ Pure computation: building I/O description
└─ Referentially transparent: same input → same description

The Runtime Interprets:

Runtime System (outside Haskell)
├─ Takes I/O description from main
├─ Interprets and executes
├─ Performs actual I/O
└─ Real side effects happen here

Separation of Concerns:
✓ Haskell program: Pure (IO description)
✓ Runtime: Effectful (actual I/O execution)
✓ Type system enforces this boundary
```

**Monad vs Non-Monad Comparison**

```haskell
-- WITHOUT Monad (impossible - doesn't compile)
bad_program = 
  putStrLn "Enter text:"
  getLine                  -- Order undefined!
  putStrLn "Processing"   -- Could execute before getLine?

-- Compiler Error: Cannot sequence IO actions without >>= operator

-- WITH Monad (correct)
good_program = 
  putStrLn "Enter text:" >>= \_ ->
  getLine >>= \input ->
  putStrLn "Processing"

-- ✓ Type system forces correct sequencing
-- ✓ Compile-time verification of I/O order
```

**Advanced: Other Monads**

```haskell
-- Monads handle different computational contexts:

-- Maybe Monad: Optional values (failure handling)
maybeComputation :: Maybe Int
maybeComputation = 
  return 5 >>= \x ->
  return (x + 3) >>= \y ->
  if y > 10 then return y else Nothing

-- List Monad: Non-determinism (multiple possibilities)
listComputation :: [Int]
listComputation = 
  [1, 2, 3] >>= \x ->
  [10, 20] >>= \y ->
  return (x + y)

-- Result: [11, 21, 12, 22, 13, 23]
-- Combines all possibilities

-- State Monad: Sequencing with state changes
-- Writer Monad: Logging computations
-- Reader Monad: Dependency injection

-- All use same >>= operator for sequencing!
```

**Key Benefits:**

| Benefit | Explanation |
|---------|----------|
| **Sequencing** | >>= operator guarantees execution order |
| **Purity** | Program remains pure despite side effects |
| **Type Safety** | Compiler verifies I/O ordering |
| **Composability** | I/O actions compose like regular computations |
| **Testability** | Pure computations easily testable |
| **Determinism** | Execution order clear and unambiguous |

**Takeaway:** Monads enable pure functional languages to express I/O and side effects by encapsulating them as descriptions (rather than direct actions), and providing the >>= operator to sequence these descriptions. The runtime then interprets the description, preserving both purity and correctness.

---

# UNIT 5: LOGIC PROGRAMMING

*[Unit 5 content continues with detailed answers for Horn Clauses, Unification, Backtracking, etc.]*

---

# UNIT 6: CONCURRENT & PARALLEL PROGRAMMING

*[Unit 6 content continues with detailed answers for Race Conditions, Semaphores, Deadlocks, etc.]*

---

# UNIT 5: LOGIC PROGRAMMING (10 Questions)

## Q1: Horn Clauses

**Question:** Represent the following English rule as a Prolog headed Horn clause: "A student is on the 'honor_roll' if their GPA is greater than 3.8".

### Answer:

**What are Horn Clauses?**

Horn clauses form the foundation of logic programming and constitute the subset of first-order logic that Prolog uses for computation. A Horn clause consists of:
- **Head** (conclusion): A single positive literal
- **Body** (premises): Zero or more positive literals

**English Rule Analysis:**
- Condition: GPA > 3.8
- Consequence: Student is on honor_roll

**Horn Clause Representation:**

```prolog
honor_roll(Student) :- gpa(Student, GPA), GPA > 3.8.
```

**Breakdown:**
- `honor_roll(Student)` = Head (what we want to prove)
- `:-` = "if" operator (implication)
- `gpa(Student, GPA)` = First body goal (fetch GPA)
- `GPA > 3.8` = Second body goal (check condition)

**Logical Interpretation:**
For any Student X, if there exists a GPA value such that gpa(X, GPA) is true AND GPA > 3.8, then honor_roll(X) is true.

**Query Usage:**
```prolog
?- honor_roll(alice).
% Returns 'yes' if alice's GPA > 3.8, 'no' otherwise

?- honor_roll(X).
% Returns all students on honor_roll
```

**Significance:**
- Horn clauses enable SLD resolution (Prolog's execution model)
- Guarantee soundness and completeness for a subset of logic
- Restrict expressiveness but ensure computational tractability

## Q2: Unification

**Question:** Predict the variable instantiations for the unification query: `?- course(cs301, X, kolhapur) = course(Y, prof_kamble, City).`

### Answer:

**Unification Process:**

Unification attempts to find variable bindings that make two terms structurally identical.

**Step-by-Step Unification:**

```
Left:  course(cs301, X, kolhapur)
Right: course(Y, prof_kamble, City)

Argument 1: cs301 = Y
  → Y = cs301 ✓

Argument 2: X = prof_kamble
  → X = prof_kamble ✓

Argument 3: kolhapur = City
  → City = kolhapur ✓
```

**Result:**
```
Y = cs301
X = prof_kamble
City = kolhapur
```

**Unification Algorithm:**
1. If both terms are atoms: unify if identical
2. If both are variables: bind first to second
3. If one is variable, other is term: bind variable to term (occurs-check)
4. If both are compound: recursively unify arguments
5. Otherwise: fail

**Key Concepts:**
- **Symmetry**: Unification works both directions
- **Occurs-Check**: Prevent infinite terms (X = f(X))
- **Substitution**: Record all variable bindings
- **Composability**: Unification of multiple terms accumulates bindings

**Practical Example:**
```prolog
?- course(cs301, X, kolhapur) = course(Y, prof_kamble, City).
X = prof_kamble,
Y = cs301,
City = kolhapur.
```

## Q3: Backtracking

**Question:** Trace the backtracking steps for `?- likes(ramesh, X), expensive(X)` if Ramesh likes 'pizza' and 'sushi', but only 'sushi' is expensive.

### Answer:

**Database:**
```prolog
likes(ramesh, pizza).
likes(ramesh, sushi).

expensive(sushi).
```

**Backtracking Execution Trace:**

```
Step 1: Query: ?- likes(ramesh, X), expensive(X)
        Goal: likes(ramesh, X)
        Match: likes(ramesh, pizza) ✓
        Unify: X = pizza
        Choice Point Created: [likes(ramesh, sushi)]

Step 2: Goal: expensive(pizza)
        Search database: No match found
        Backtrack triggered ❌

Step 3: Backtrack to choice point
        Remove X = pizza binding
        Try alternative: likes(ramesh, sushi) ✓
        Unify: X = sushi

Step 4: Goal: expensive(sushi)
        Match: expensive(sushi) ✓
        Success! Return: X = sushi ✅
```

**Execution Tree:**
```
        ?- likes(ramesh, X), expensive(X)
                    |
         likes(ramesh, X)
           /            \
       pizza          sushi
         |              |
    expensive?       expensive?
         |              |
        FAIL          SUCCESS
         |           (X = sushi)
      Backtrack
```

**Key Concepts:**
- **Choice Points**: Created when multiple clauses match
- **Backtracking**: Returns to choice point when goal fails
- **Depth-First Search**: Explores one branch fully before others
- **Exhaustive Search**: Finds all solutions through repeated backtracking

## Q4: Arithmetic in Logic Programming

**Question:** Why does `?- X = 5 + 5` not result in `X = 10`? Provide the correct Prolog statement using the `is` operator.

### Answer:

**The Problem:**

```prolog
?- X = 5 + 5.
X = 5+5.              % NOT X = 10 !
```

**Why This Happens:**

- `=` is **unification operator**, not arithmetic evaluation
- `5 + 5` is treated as compound term with functor `+` and arguments 5, 5
- X unifies with the term `+(5, 5)`, representing the expression itself
- No arithmetic computation occurs

**The Solution - Using `is` Operator:**

```prolog
?- X is 5 + 5.
X = 10.               % Correct!
```

**Key Differences:**

| Operator | Operation | Result |
|----------|-----------|--------|
| `X = 5 + 5` | Unification | `X = +(5,5)` (term) |
| `X is 5 + 5` | Arithmetic Eval | `X = 10` (number) |
| `10 = 5 + 5` | Unification Fails | No |
| `10 is 5 + 5` | Evaluation | True |

**Important Constraints:**

```prolog
% RIGHT: Right side must be fully instantiated (ground)
?- X is 2 + 3.
X = 5. ✓

% WRONG: Cannot evaluate with unbound variables
?- X is Y + 5.
ERROR: Unbound variable 'Y' ✗

% RIGHT: Check if value matches
?- 15 is 10 + 5.
true. ✓
```

**Why This Design?**

Logic programming keeps logic (unification) separate from arithmetic (evaluation):
- **Purity**: Unification has no side effects
- **Declarativity**: Express relationships without computing
- **Control**: Explicitly choose when to evaluate

## Q5: The Cut Operator (!)

**Question:** How to use the Cut operator (!) to find only the first available flight and stop searching for alternatives?

### Answer:

**What is Cut (!)?**

Cut is a special goal that:
- Succeeds immediately
- Eliminates all choice points created since the parent goal unified
- Prevents backtracking to alternative clauses

**Without Cut - Finds All Flights:**

```prolog
flight(delhi, mumbai, 1400).
flight(delhi, mumbai, 1600).
flight(delhi, mumbai, 1900).

?- flight(delhi, mumbai, Time).
Time = 1400 ;
Time = 1600 ;
Time = 1900 ;
```

**With Cut - Finds First Flight Only:**

```prolog
first_flight(From, To, Time) :- flight(From, To, Time), !.

?- first_flight(delhi, mumbai, Time).
Time = 1400.
% No more solutions on backtracking
```

**Flight Search Example:**

```prolog
% Without cut: returns all alternatives
book_flight_all(From, To, Flight) :-
    available_flight(From, To, Flight).

% With cut: returns only first available
book_flight_first(From, To, Flight) :-
    available_flight(From, To, Flight), !.

% Using cut strategically
prefer_direct_flight(From, To, Flight) :-
    direct_flight(From, To, Flight), !.
prefer_direct_flight(From, To, Flight) :-
    connecting_flight(From, To, Flight).
```

**Cut Semantics:**

```
Without Cut:
find_option(X) :- option1(X).     % Try option1
find_option(X) :- option2(X).     % Try option2 if option1 fails
find_option(X) :- option3(X).     % Try option3 if option2 fails

With Cut:
find_first(X) :- option1(X), !.   % Commit to option1
find_first(X) :- option2(X).      % Never reached if option1 succeeds
```

**Important Notes:**
- Cut commits to current clause
- Prevents trying other clauses of same predicate
- Use carefully: can introduce logical errors if misplaced
- Red cut (incorrect logic) vs green cut (optimization)

## Q6: List Processing

**Question:** Write a Prolog rule `is_first(X, List)` that succeeds if X is the head (first element) of the list.

### Answer:

**List Structure in Prolog:**

```prolog
[1, 2, 3, 4, 5]          % Concrete list
[H|T]                     % [Head | Tail] pattern
[H|[]]                    % Single element list
[]                        % Empty list
```

**The Rule:**

```prolog
is_first(X, [X|_]).
```

**Explanation:**
- `X` : First element (variable)
- `[X|_]` : List pattern matching the head
- `_` : Tail (any value, ignored)

**Usage Examples:**

```prolog
?- is_first(apple, [apple, banana, orange]).
true.

?- is_first(X, [first, second, third]).
X = first.

?- is_first(second, [first, second, third]).
false.
```

**More Complex List Operations:**

```prolog
% Check second element
is_second(X, [_|[X|_]]).

% Check last element
is_last(X, [X]).
is_last(X, [_|T]) :- is_last(X, T).

% Length of list
list_length([], 0).
list_length([_|T], N) :- list_length(T, N1), N is N1 + 1.

% Member of list
member(X, [X|_]).
member(X, [_|T]) :- member(X, T).
```

**Pattern Matching Power:**

```prolog
% Extract different parts
first(X, [X|_]).
rest([_|T], T).
pair(X, Y, [X, Y|_]).
```

## Q7: Generate-and-Test Pattern

**Question:** Explain the generate-and-test pattern in Prolog with an example of finding perfect cube numbers between 1 and 1000.

### Answer:

**Generate-and-Test Pattern:**

The generate-and-test paradigm is a problem-solving strategy where:
1. **Generate**: Produce candidate solutions (usually through backtracking)
2. **Test**: Check if each candidate satisfies the constraints

This is the essence of declarative logic programming - specify WHAT to find, not HOW to find it.

**Example: Perfect Cubes**

```prolog
% Generate numbers 1 to 1000
between(Low, High, Low) :- Low =< High.
between(Low, High, X) :- Low < High, Low1 is Low + 1, between(Low1, High, X).

% Test if perfect cube
is_perfect_cube(N) :-
    N > 0,
    X is round(N ** (1/3)),
    X * X * X =:= N.

% Find perfect cubes (generate-and-test)
perfect_cube_between(N) :-
    between(1, 1000, N),
    is_perfect_cube(N).
```

**Query Execution:**

```prolog
?- perfect_cube_between(X).
X = 1 ;
X = 8 ;
X = 27 ;
X = 64 ;
X = 125 ;
X = 216 ;
X = 343 ;
X = 512 ;
X = 729 ;
X = 1000.
```

**Execution Trace:**

```
generate_and_test(1)  → test(1 is cube?) → true
generate_and_test(2)  → test(2 is cube?) → false
generate_and_test(3)  → test(3 is cube?) → false
...
generate_and_test(8)  → test(8 is cube?) → true (2³=8)
...
generate_and_test(27) → test(27 is cube?) → true (3³=27)
```

**Another Example: Finding Pythagorean Triples**

```prolog
% Find Pythagorean triples (a, b, c) where a² + b² = c²
pythag(X, Y, Z) :-
    between(1, 50, X),
    between(X, 50, Y),
    between(1, 50, Z),
    X*X + Y*Y =:= Z*Z.

?- pythag(A, B, C).
A = 3, B = 4, C = 5 ;
A = 5, B = 12, C = 13 ;
A = 6, B = 8, C = 10 ;
A = 8, B = 15, C = 17 ;
A = 9, B = 12, C = 15 ;
A = 12, B = 16, C = 20.
```

**Advantages:**
- Declarative: Specify constraints, not algorithm
- Automatic backtracking: Finds all solutions
- Efficient for small solution spaces

**Limitations:**
- Can be slow for large search spaces
- May generate many invalid candidates before testing
- Better to use constraints (e.g., CLP) for optimization

## Q8: Closed-World Assumption (CWA)

**Question:** Explain the Closed-World Assumption in Prolog with an example of citizen/1 predicate.

### Answer:

**Closed-World Assumption (CWA):**

The Closed-World Assumption states that:
- **If a fact cannot be proven true from the knowledge base, it is assumed to be FALSE**
- What is not known to be true is false
- In classical logic: Unknown ≠ False; In Prolog: Unknown = False

**Example: Citizen Database**

```prolog
% Knowledge base
citizen(alice).
citizen(bob).
citizen(charlie).

% NOT in knowledge base:
% citizen(dave).
% citizen(eve).
```

**Query Results:**

```prolog
?- citizen(alice).
true.

?- citizen(bob).
true.

?- citizen(dave).
false.  % CWA: Not in KB → FALSE (not UNKNOWN)

?- citizen(X).
X = alice ;
X = bob ;
X = charlie.
```

**Why is this important?**

| Assumption | Unknown Fact | Result |
|-----------|--------------|--------|
| Closed-World (Prolog) | `citizen(dave)` | FALSE ✓ |
| Open-World (Classical) | `citizen(dave)` | UNKNOWN ? |

**Practical Example: Loan Approval System**

```prolog
% Who has valid credit?
has_valid_credit(alice).
has_valid_credit(bob).

% Who can get a loan?
can_get_loan(X) :- has_valid_credit(X).

?- can_get_loan(alice).
true.   % Alice is in KB

?- can_get_loan(charlie).
false.  % Charlie not in KB → CWA → FALSE
```

**CWA in Negation:**

```prolog
% Rule: Not a criminal if no criminal record
is_safe(X) :- \+ has_criminal_record(X).

has_criminal_record(criminal1).
has_criminal_record(criminal2).

?- is_safe(alice).
true.   % alice NOT in criminal DB → CWA → \+ false → true

?- is_safe(criminal1).
false.  % criminal1 IS in criminal DB → CWA → \+ true → false
```

**Implications:**

```prolog
% This assumes all persons in our KB are known
person(alice).
person(bob).

% Query for unknown person
?- person(dave).
false.  % NOT UNKNOWN - definitively FALSE per CWA

% To handle truly unknown:
% Use assertion/retraction or external databases
```

**Contrast with Open-World:**

```
Classical Logic:
  citizen(dave) = UNKNOWN (no information)
  
Prolog (CWA):
  citizen(dave) = FALSE (not in knowledge base)
  
Impact:
  - Prolog: Efficient, clean semantics, makes decisions
  - Classical: Conservative, requires explicit negation
```

**Limitations of CWA:**
- Incompleteness: May reject valid solutions
- Database dependency: Results vary with KB contents
- Negation-as-failure: `\+ P` assumes P cannot be proven

## Q9: Database Manipulation with assert/1

**Question:** Explain how dynamic predicates work in Prolog using assert/1 to add facts at runtime.

### Answer:

**Dynamic Predicates:**

Dynamic predicates can be modified during execution using:
- `assert/1` or `asserta/1` (add at beginning) / `assertz/1` (add at end)
- `retract/1` (remove a fact)
- `retractall/1` (remove all matching facts)

By default, Prolog predicates are STATIC (fixed). Must declare dynamic:

```prolog
:- dynamic(employee/2).  % Declares employee/2 as dynamic
```

**Example: Employee Database**

```prolog
:- dynamic(employee/2).

% Initial static facts
employee(alice, sales).
employee(bob, engineering).

% Add new employees at runtime
add_employee(Name, Dept) :-
    assertz(employee(Name, Dept)).

% Query all employees
all_employees :-
    employee(X, Dept),
    format('~w works in ~w~n', [X, Dept]),
    fail.
all_employees.
```

**Execution Timeline:**

```
Initial state:
  employee(alice, sales)
  employee(bob, engineering)

?- add_employee(charlie, marketing).
Result: Added employee(charlie, marketing)

?- all_employees.
alice works in sales
bob works in engineering
charlie works in marketing

?- add_employee(diana, sales).
Result: Added employee(diana, sales)

?- employee(X, sales).
X = alice ;
X = diana.
```

**assert vs asserta vs assertz:**

```prolog
:- dynamic(color/1).

% Initial state:
assertz(color(red)).    % [red]
assertz(color(blue)).   % [red, blue]

% Now: color(red), color(blue)

asserta(color(green)).  % [green, red, blue]
?- color(X).
X = green ;    % Matches first
X = red ;
X = blue.

assertz(color(yellow)). % [green, red, blue, yellow]
?- color(X).
X = green ;
X = red ;
X = blue ;
X = yellow.
```

**Removal: retract/1**

```prolog
:- dynamic(product/2).

assertz(product(apple, 5)).
assertz(product(banana, 3)).

?- product(X, Y).
X = apple, Y = 5 ;
X = banana, Y = 3.

% Remove apple
retract(product(apple, 5)).

?- product(X, Y).
X = banana, Y = 3.

% Remove all products
retractall(product(_, _)).

?- product(X, Y).
false.
```

**Practical Example: Counter**

```prolog
:- dynamic(counter/1).

counter(0).

increment_counter :-
    retract(counter(N)),
    N1 is N + 1,
    assertz(counter(N1)).

get_counter(N) :- counter(N).

?- get_counter(N).
N = 0.

?- increment_counter, increment_counter, get_counter(N).
N = 2.
```

**Database Manipulation Pattern:**

```
Stateless Approach:
  fact(alice).
  fact(bob).
  
Dynamic Approach:
  :- dynamic(person/1).
  
  add_person(X) :- assertz(person(X)).
  remove_person(X) :- retract(person(X)).
  clear_persons :- retractall(person(_)).
  
Impact:
  - State persists across queries
  - Modifies global knowledge base
  - Useful for simulations, logs, counters
```

**Important Considerations:**
- Dynamic predicates are slower than static facts
- State changes are NOT automatically undone on backtracking
- In pure logic, avoid mutable state when possible
- Use for: counters, logs, configuration, simulation

## Q10: Declarative vs Procedural Thinking

**Question:** Compare declarative and procedural approaches by implementing member/2 predicate in Prolog and comparing it with C language loop implementation.

### Answer:

**Declarative Programming (Prolog):**
- **WHAT** to compute (describe problem)
- Specify constraints and relationships
- System finds solution through logical inference
- Automatic backtracking

**Procedural Programming (C, Java):**
- **HOW** to compute (describe algorithm)
- Step-by-step instructions
- Explicit control flow
- Manual loop management

**Example 1: member/2 - Finding Element in List**

**Prolog (Declarative):**

```prolog
% Define membership recursively
member(X, [X|_]).           % Base case: X is head
member(X, [_|T]) :-         % Recursive case: search tail
    member(X, T).

% Usage:
?- member(2, [1, 2, 3, 4, 5]).
true.

?- member(X, [apple, banana, orange]).
X = apple ;
X = banana ;
X = orange.

?- member(apple, [apple, banana, orange]).
true.
```

**C (Procedural):**

```c
#include <stdio.h>
#include <stdbool.h>

bool member(int x, int list[], int length) {
    for (int i = 0; i < length; i++) {
        if (list[i] == x) {
            return true;  // Found
        }
    }
    return false;  // Not found
}

int main() {
    int list[] = {1, 2, 3, 4, 5};
    int length = 5;
    
    if (member(2, list, length)) {
        printf("2 is in the list\n");  // Output: 2 is in the list
    }
    
    return 0;
}
```

**Key Differences:**

| Aspect | Prolog | C |
|--------|--------|---|
| **Approach** | Pattern matching | Explicit iteration |
| **Search** | Automatic backtracking | Manual if logic |
| **Multiple Solutions** | Yes (natural) | No (find first) |
| **Lines of Code** | 2 | 10+ |
| **Loop Management** | Automatic recursion | Manual for loop |

**Example 2: Sum of List**

**Prolog (Declarative):**

```prolog
sum_list([], 0).                    % Base: empty list = 0
sum_list([H|T], Sum) :-
    sum_list(T, RestSum),
    Sum is H + RestSum.

?- sum_list([1, 2, 3, 4, 5], Sum).
Sum = 15.
```

**C (Procedural):**

```c
int sum_list(int list[], int length) {
    int sum = 0;
    for (int i = 0; i < length; i++) {
        sum += list[i];
    }
    return sum;
}

int main() {
    int list[] = {1, 2, 3, 4, 5};
    printf("Sum: %d\n", sum_list(list, 5));  // Output: Sum: 15
    return 0;
}
```

**Advantage Comparison:**

```
Prolog Advantages:
  ✓ Concise and readable
  ✓ Multiple solutions automatically
  ✓ No off-by-one errors
  ✓ Logical correctness
  
Prolog Disadvantages:
  ✗ Slower execution
  ✗ Memory overhead for backtracking
  
C Advantages:
  ✓ Fast execution
  ✓ Explicit control
  ✓ Low memory overhead
  
C Disadvantages:
  ✗ More verbose
  ✗ Manual loop management
  ✗ Errors: off-by-one, boundary conditions
```

**Execution Model Comparison:**

```
Prolog Execution (member/2 on [1, 2, 3]):
  ?- member(2, [1, 2, 3])
  → Check if 2 == 1? No → Try next rule
  → member(2, [2, 3])
  → Check if 2 == 2? YES → SUCCESS

C Execution (member on {1, 2, 3}):
  i=0: if(1 == 2)? No → continue
  i=1: if(2 == 2)? YES → return true
```

**When to Use Each:**

| Use Prolog When | Use C When |
|-----------------|-----------|
| Logic-heavy problems | Performance critical |
| Pattern matching needed | Real-time systems |
| Multiple solutions wanted | Hardware interaction |
| AI/search problems | Embedded systems |
| Rapid prototyping | Large data processing |

**Paradigm Mindset:**

```
Procedural Thinking:
  "To find member, I loop through each element,
   check if it matches, return true if found,
   false if loop ends."

Declarative Thinking:
  "A member is either the head of the list
   or a member of the tail. Done."
```

**Conclusion:**
Prolog demonstrates how **describing the problem** (declarative) leads to automatic solutions, while C requires **describing the algorithm** (procedural). Modern languages often blend both paradigms for flexibility and performance.

---

# Unit 6: Concurrent Programming

## Overview

Concurrent programming deals with multiple processes/threads executing simultaneously. Key concepts:
- **Concurrency**: Multiple executions at overlapping times
- **Parallelism**: Multiple executions at exactly same time
- **Synchronization**: Coordinating access to shared resources
- **Race Conditions**: When output depends on execution order
- **Deadlock**: Circular waiting for resources

---

## Q1: Race Conditions

**Question:** Explain race conditions with an example of concurrent updates to Total_Sales. Show the timeline and results.

### Answer:

**Race Condition Definition:**

A race condition occurs when:
- Multiple processes/threads access shared resource
- Execution order affects outcome
- Result depends on TIMING (races between processes)
- Unpredictable output

**Example: Total_Sales Counter**

Initial value: `Total_Sales = 1000`

**Scenario: Two threads updating sales**

Thread 1 sells 50: `Total_Sales = Total_Sales + 50;`
Thread 2 sells 30: `Total_Sales = Total_Sales + 30;`

Expected result: 1080 (1000 + 50 + 30)

**Race Condition Timeline:**

```
Correct Execution:
  Time | Thread 1         | Thread 2         | Total_Sales
  -----+------------------+------------------+-----------
   1   | Read: 1000       |                  | 1000
   2   | Add 50: 1050     |                  | 1000
   3   | Write: 1050      |                  | 1050
   4   |                  | Read: 1050       | 1050
   5   |                  | Add 30: 1080     | 1050
   6   |                  | Write: 1080      | 1080 ✓

Race Condition (Lost Update):
  Time | Thread 1         | Thread 2         | Total_Sales
  -----+------------------+------------------+-----------
   1   | Read: 1000       |                  | 1000
   2   | Read: 1000       |                  | 1000
   3   | Add 50: 1050     |                  | 1000
   4   | Write: 1050      |                  | 1050
   5   |                  | Add 30: 1030     | 1050
   6   |                  | Write: 1030      | 1030 ✗
        Thread 2's update LOST! Should be 1080, got 1030
```

**Java Code Demonstrating Race Condition:**

```java
class SalesCounter {
    private int total_sales = 1000;
    
    public void add_sales(int amount) {
        int temp = total_sales;      // Read
        temp = temp + amount;         // Compute
        total_sales = temp;           // Write
    }
    
    public int get_total() {
        return total_sales;
    }
}

public class RaceConditionDemo {
    public static void main(String[] args) throws InterruptedException {
        SalesCounter sales = new SalesCounter();
        
        // Thread 1: Add 50
        Thread t1 = new Thread(() -> {
            for (int i = 0; i < 50; i++) {
                sales.add_sales(1);  // Add 50 times
            }
        });
        
        // Thread 2: Add 30
        Thread t2 = new Thread(() -> {
            for (int i = 0; i < 30; i++) {
                sales.add_sales(1);  // Add 30 times
            }
        });
        
        t1.start();
        t2.start();
        t1.join();
        t2.join();
        
        System.out.println("Final: " + sales.get_total());
        // Expected: 1080
        // Actual: Sometimes 1050, 1060, 1070, 1080 (varies!)
    }
}
```

**Solution: Synchronization**

```java
class SalesCounter {
    private int total_sales = 1000;
    
    public synchronized void add_sales(int amount) {
        int temp = total_sales;
        temp = temp + amount;
        total_sales = temp;
    }
    
    public synchronized int get_total() {
        return total_sales;
    }
}
// Now always outputs: 1080 ✓
```

**Problem/Effect of Race Condition:**
- Unpredictable results
- Hard to debug (works sometimes, fails other times)
- Data corruption
- Critical in banking, ticketing systems

## Q2: Binary Semaphores

**Question:** Explain binary semaphores with an example of printer access control. Show wait/signal operations.

### Answer:

**Binary Semaphore:**

A binary semaphore is a synchronization primitive with two states:
- **1 (Available)**: Resource is free
- **0 (Unavailable)**: Resource is occupied

**Operations:**

```
wait(S):      if S == 1, decrement to 0 (acquire resource)
              else, wait (block until S == 1)
              
signal(S):    increment S to 1 (release resource)
              wake up one waiting process
```

**Example: Printer Access Control**

```
Semaphore Printer_Sem = 1   // Initially available
```

**Multiple Processes Using Printer:**

```
Process 1               Process 2               Process 3
├─ wait(Printer_Sem)    ├─ wait(Printer_Sem)    ├─ wait(Printer_Sem)
│  S = 0 ✓              │  S = 0, BLOCKED       │  S = 0, BLOCKED
├─ Print docs (5 sec)   │  ... waiting          │  ... waiting
├─ signal(Printer_Sem)  │                       │
│  S = 1                │                       │
└─ Continue             │  Wake up, S = 0       │
                        ├─ Print docs (3 sec)   │
                        ├─ signal(Printer_Sem)  │
                        │  S = 1                │
                        └─ Continue             │  Wake up, S = 0
                                                ├─ Print docs (4 sec)
                                                ├─ signal(Printer_Sem)
                                                │  S = 1
                                                └─ Continue
```

**Timeline Diagram:**

```
Time | Process 1      | Process 2    | Process 3    | Printer | Sem
-----|----------------|--------------|--------------|---------|-----
0    | wait(S)        | wait(S)      | wait(S)      | FREE    | 1
1    | acquired ✓     | BLOCKED      | BLOCKED      | P1 uses | 0
2    | printing...    | waiting      | waiting      | P1 uses | 0
3    | printing...    | waiting      | waiting      | P1 uses | 0
4    | printing...    | waiting      | waiting      | P1 uses | 0
5    | printing...    | waiting      | waiting      | P1 uses | 0
6    | signal(S)      | waiting      | waiting      | P1 uses | 0
7    | released       | acquired ✓   | BLOCKED      | P2 uses | 0
8    | free           | printing...  | waiting      | P2 uses | 0
9    | free           | printing...  | waiting      | P2 uses | 0
10   | free           | signal(S)    | waiting      | FREE    | 1
11   | free           | released     | acquired ✓   | P3 uses | 0
12   | free           | free         | printing...  | P3 uses | 0
```

**Java Implementation:**

```java
class PrinterResource {
    private Semaphore printerSem = new Semaphore(1);  // Binary semaphore
    private String printerName = "LaserPrinter-1";
    
    public void print(String docName) {
        try {
            printerSem.acquire();           // wait()
            System.out.println(Thread.currentThread().getName() + 
                             " acquired printer");
            
            System.out.println("Printing: " + docName);
            Thread.sleep(2000);              // Simulate printing
            
            System.out.println("Finished: " + docName);
        } catch (InterruptedException e) {
            e.printStackTrace();
        } finally {
            printerSem.release();            // signal()
            System.out.println(Thread.currentThread().getName() + 
                             " released printer");
        }
    }
}

public class PrinterDemo {
    public static void main(String[] args) {
        PrinterResource printer = new PrinterResource();
        
        // Three processes trying to print
        Thread p1 = new Thread(() -> printer.print("Report.pdf"), "P1");
        Thread p2 = new Thread(() -> printer.print("Invoice.pdf"), "P2");
        Thread p3 = new Thread(() -> printer.print("Resume.pdf"), "P3");
        
        p1.start();
        p2.start();
        p3.start();
    }
}

/* Output (sequential access):
P1 acquired printer
Printing: Report.pdf
Finished: Report.pdf
P1 released printer
P2 acquired printer
Printing: Invoice.pdf
Finished: Invoice.pdf
P2 released printer
P3 acquired printer
Printing: Resume.pdf
Finished: Resume.pdf
P3 released printer
*/
```

**Pseudocode:**

```
PROCESS 1:
  wait(Printer_Sem)      // Acquire
  print_document()       // Critical section
  signal(Printer_Sem)    // Release

PROCESS 2:
  wait(Printer_Sem)      // Blocked until P1 signals
  print_document()
  signal(Printer_Sem)

PROCESS 3:
  wait(Printer_Sem)      // Blocked until P2 signals
  print_document()
  signal(Printer_Sem)
```

**Key Features:**
- **Atomicity**: wait/signal are atomic operations
- **Mutual Exclusion**: Only one process in critical section
- **FIFO Queue**: Waiting processes served in order (typically)
- **No Busy Waiting**: Processes don't consume CPU while waiting

**Advantages vs Disadvantages:**

| Aspect | Semaphore |
|--------|-----------|
| ✓ Simple mechanism | Low overhead |
| ✓ Proven effective | For binary case |
| ✗ Easy to misuse | Forget signal/wait |
| ✗ No ownership | Different thread can signal |
| ✗ Limited expressiveness | Only 0/1 states |

## Q3: Deadlock

**Question:** Explain deadlock with an example of Scanner/Plotter circular wait. Draw the resource allocation graph.

### Answer:

**Deadlock Definition:**

Deadlock occurs when:
- Two or more processes are blocked
- Each waiting for resource held by another
- Circular wait: P1 → R1 → P2 → R2 → P1
- System is STUCK (no progress possible)

**Necessary Conditions for Deadlock (All 4 must be true):**

1. **Mutual Exclusion**: Resources cannot be shared
2. **Hold and Wait**: Process holds resource while waiting for another
3. **No Preemption**: Cannot forcibly take resource
4. **Circular Wait**: Circular chain of processes waiting

**Example: Scanner and Plotter**

```
Process A:
  acquire(Scanner)      // ✓ Got Scanner
  use_scanner()
  acquire(Plotter)      // ✗ WAITING for Plotter (held by Process B)

Process B:
  acquire(Plotter)      // ✓ Got Plotter
  use_plotter()
  acquire(Scanner)      // ✗ WAITING for Scanner (held by Process A)

RESULT: DEADLOCK! Both waiting for resource held by other.
```

**Resource Allocation Graph:**

```
Process A          Process B
   |                 |
   ├─ holds          ├─ holds
   |                 |
   ↓                 ↓
Scanner ←───────── Plotter
   ↑                 ↓
   └─ waits ── waits ─┘

Circular Wait:
  A → Scanner → (held by A)
  B → Plotter → (held by B)
  A waits for Plotter (held by B)
  B waits for Scanner (held by A)
  CYCLE!
```

**Timeline Showing Deadlock:**

```
Time | Process A              | Process B           | Scanner | Plotter | Status
-----|------------------------|---------------------|---------|---------|----------
1    | acquire(Scanner) ✓     |                     | A       | FREE    |
2    | using scanner...       | acquire(Plotter) ✓  | A       | B       |
3    | acquire(Plotter)...    | using plotter...    | A       | B       | A WAITING
4    | WAITING ✗              | acquire(Scanner)... | A       | B       | B WAITING
5    | WAITING ✗              | WAITING ✗           | A       | B       | DEADLOCK!
6    | WAITING ✗              | WAITING ✗           | A       | B       | DEADLOCK!
∞    | FOREVER DEADLOCKED     | FOREVER DEADLOCKED  | A       | B       | STUCK!
```

**Java Code Demonstrating Deadlock:**

```java
public class DeadlockDemo {
    static final Object Scanner = new Object();
    static final Object Plotter = new Object();
    
    public static void main(String[] args) {
        // Thread A
        Thread threadA = new Thread(() -> {
            synchronized(Scanner) {                    // Acquire Scanner
                System.out.println("A: Acquired Scanner");
                
                try { Thread.sleep(100); } catch(InterruptedException e) {}
                
                System.out.println("A: Waiting for Plotter...");
                synchronized(Plotter) {                // Wait for Plotter
                    System.out.println("A: Acquired Plotter");
                }
            }
        });
        
        // Thread B
        Thread threadB = new Thread(() -> {
            synchronized(Plotter) {                    // Acquire Plotter
                System.out.println("B: Acquired Plotter");
                
                try { Thread.sleep(100); } catch(InterruptedException e) {}
                
                System.out.println("B: Waiting for Scanner...");
                synchronized(Scanner) {                // Wait for Scanner
                    System.out.println("B: Acquired Scanner");
                }
            }
        });
        
        threadA.start();
        threadB.start();
        // DEADLOCK! Neither thread completes.
    }
}

/* Output:
A: Acquired Scanner
B: Acquired Plotter
A: Waiting for Plotter...
B: Waiting for Scanner...
[Program hangs indefinitely]
*/
```

**Solution 1: Resource Ordering**

```java
public static void main(String[] args) {
    // ALWAYS acquire resources in same order: Scanner then Plotter
    
    Thread threadA = new Thread(() -> {
        synchronized(Scanner) {
            synchronized(Plotter) {
                System.out.println("A: Got both resources");
            }
        }
    });
    
    Thread threadB = new Thread(() -> {
        synchronized(Scanner) {      // Same order as A!
            synchronized(Plotter) {
                System.out.println("B: Got both resources");
            }
        }
    });
    
    threadA.start();
    threadB.start();
    // No deadlock - resources acquired in consistent order
}
```

**Solution 2: Timeout**

```java
synchronized(Scanner) {
    boolean gotPlotter = /* attempt to acquire with timeout */;
    if (gotPlotter) {
        // Use resources
    } else {
        // Release Scanner and retry
    }
}
```

**Deadlock Conditions and Prevention:**

| Condition | Example | Prevention |
|-----------|---------|-----------|
| **Mutual Exclusion** | Only one can print | Cannot remove |
| **Hold and Wait** | Holds scanner, waits | Acquire all at once |
| **No Preemption** | Cannot take scanner | Add preemption |
| **Circular Wait** | A→B→C→A | Resource ordering |

**Prevention Strategy Matrix:**

```
To prevent deadlock, BREAK at least ONE condition:

1. Remove Mutual Exclusion
   - Make resources shareable (not applicable for devices)
   
2. Remove Hold and Wait
   - Acquire all resources before starting
   - Or acquire none if any unavailable
   
3. Add Preemption
   - Force process to release all resources
   - Restart when all available
   
4. Remove Circular Wait
   - Define total ordering of resources
   - Always acquire in same order
```

**Prevention Example (Best Practice):**

```java
public void scanAndPrint() {
    // ORDERED acquisition: always Scanner first, then Plotter
    synchronized(Scanner) {
        synchronized(Plotter) {
            scan();
            print();
        }
    }
}
```

## Q4: Synchronization Primitives

**Question:** Explain different synchronization methods in Java. Show synchronized block, ReentrantLock, and Condition variables.

### Answer:

**Synchronization Primitives in Java:**

| Primitive | Usage | Reentrant | Fairness | Conditions |
|-----------|-------|-----------|----------|-----------|
| **synchronized** | Simple mutual exclusion | Yes | No | No |
| **ReentrantLock** | Flexible locking | Yes | Yes | Yes |
| **Semaphore** | Resource counting | N/A | Yes | No |
| **ReadWriteLock** | Reader/writer scenarios | Yes | Yes | Yes |

**Method 1: synchronized (Intrinsic Lock)**

```java
public class Counter {
    private int count = 0;
    
    // Synchronized method
    public synchronized void increment() {
        count++;
    }
    
    public synchronized int getCount() {
        return count;
    }
}

// Alternative: Synchronized block (more granular)
public class Counter2 {
    private int count = 0;
    private Object lock = new Object();
    
    public void increment() {
        synchronized(lock) {         // Acquire lock on 'lock' object
            count++;                 // Critical section
        }                            // Release lock
    }
    
    public int getCount() {
        synchronized(lock) {
            return count;
        }
    }
}
```

**Method 2: ReentrantLock (Explicit Lock)**

```java
import java.util.concurrent.locks.*;

public class Counter3 {
    private int count = 0;
    private Lock lock = new ReentrantLock();
    
    public void increment() {
        lock.lock();                 // Acquire lock
        try {
            count++;                 // Critical section
        } finally {
            lock.unlock();           // Always release (even if exception)
        }
    }
    
    public int getCount() {
        lock.lock();
        try {
            return count;
        } finally {
            lock.unlock();
        }
    }
    
    // Trylock with timeout
    public boolean incrementIfAvailable() {
        if (lock.tryLock(1, TimeUnit.SECONDS)) {  // Wait 1 second max
            try {
                count++;
                return true;
            } finally {
                lock.unlock();
            }
        }
        return false;  // Couldn't acquire lock
    }
}
```

**Method 3: Condition Variables (Wait/Notify)**

Problem: Producer needs to wait when buffer full; Consumer waits when empty.

```java
import java.util.LinkedList;
import java.util.Queue;
import java.util.concurrent.locks.*;

public class BoundedBuffer<T> {
    private Queue<T> buffer = new LinkedList<>();
    private int capacity = 5;
    private Lock lock = new ReentrantLock();
    private Condition notFull = lock.newCondition();  // Signal when not full
    private Condition notEmpty = lock.newCondition(); // Signal when not empty
    
    // Producer puts item
    public void put(T item) throws InterruptedException {
        lock.lock();
        try {
            while (buffer.size() >= capacity) {
                System.out.println("Buffer full, waiting...");
                notFull.await();  // Wait for space
            }
            buffer.add(item);
            System.out.println("Produced: " + item);
            notEmpty.signal();   // Wake up waiting consumer
        } finally {
            lock.unlock();
        }
    }
    
    // Consumer takes item
    public T take() throws InterruptedException {
        lock.lock();
        try {
            while (buffer.isEmpty()) {
                System.out.println("Buffer empty, waiting...");
                notEmpty.await();  // Wait for item
            }
            T item = buffer.remove();
            System.out.println("Consumed: " + item);
            notFull.signal();    // Wake up waiting producer
            return item;
        } finally {
            lock.unlock();
        }
    }
}
```

**Usage Example:**

```java
public class ProducerConsumer {
    public static void main(String[] args) {
        BoundedBuffer<Integer> buffer = new BoundedBuffer<>();
        
        // Producer thread
        Thread producer = new Thread(() -> {
            try {
                for (int i = 1; i <= 10; i++) {
                    buffer.put(i);
                    Thread.sleep(100);
                }
            } catch (InterruptedException e) {}
        });
        
        // Consumer thread
        Thread consumer = new Thread(() -> {
            try {
                for (int i = 0; i < 10; i++) {
                    buffer.take();
                    Thread.sleep(200);
                }
            } catch (InterruptedException e) {}
        });
        
        producer.start();
        consumer.start();
    }
}
```

**Comparison Table:**

| Feature | synchronized | ReentrantLock |
|---------|--------------|---------------|
| Fairness | Not guaranteed | Optional (fairness flag) |
| Timeout | No | Yes (tryLock) |
| Conditions | Limited (wait/notify) | Full (Condition) |
| Reentrant | Yes | Yes |
| Exception safety | Managed by JVM | Must use finally |
| Performance | Optimized JIT | Varies |

**Execution Timeline (Producer-Consumer):**

```
Time | Producer    | Lock | Buffer | Consumer    | Status
-----|-------------|------|--------|-------------|--------
1    | put(1)      | acq  | {1}    | waiting     | Buffer has data
2    | put(2)      | rel  | {1,2}  | signal wake | Consumer woken
3    | put(3)      | acq  | {1,2,3}| take()      | Both active
4    | waiting     | -    | {2,3}  | take()      | Producer waits
5    | waiting     | -    | {3}    | take()      | Producer waiting
6    | waiting     | -    | {}     | signal wake | Buffer empty
7    | signal acq  | acq  | {4}    | waiting     | Producer resumes
8    | put(5)      | rel  | {4,5}  | signal wake | Consumer woken
```

**Synchronization Best Practices:**

```
1. Use synchronized for simple cases
   public synchronized void increment() { count++; }

2. Use ReentrantLock for complex scenarios
   - Multiple conditions
   - Timeout requirements
   - Fairness needed

3. Use tryLock to avoid deadlock
   if (lock.tryLock()) {
       try { /* work */ } finally { lock.unlock(); }
   }

4. Always use try-finally with explicit locks
   lock.lock();
   try {
       /* critical section */
   } finally {
       lock.unlock();
   }

5. Minimize critical section size
   // Don't hold lock longer than needed
```

## Q5: Monitors

**Question:** Explain monitors and how they provide automatic mutual exclusion. Compare with semaphores.

### Answer:

**Monitor Definition:**

A monitor is a synchronization construct that:
- Encapsulates a shared resource + synchronization code
- **Automatic mutual exclusion**: Only one process in monitor at a time
- Higher-level abstraction than semaphores
- Combines lock and condition variables

**Key Characteristics:**

```
Monitor Structure:
┌─────────────────────────────────┐
│ Shared Data (private)           │
│  - shared_var1                  │
│  - shared_var2                  │
├─────────────────────────────────┤
│ Monitor Procedures (public)     │
│  - procedure1()                 │
│  - procedure2()                 │
├─────────────────────────────────┤
│ Condition Variables (internal)  │
│  - cond1, cond2                 │
│  wait(), signal()               │
└─────────────────────────────────┘

Entry: Lock acquired automatically
Exit: Lock released automatically
```

**Example: Bank Account Monitor**

```java
public class BankAccount {  // This is a MONITOR
    // Shared data (private - protected by monitor)
    private double balance = 0;
    private Object lock = new Object();
    
    // Condition variables
    private boolean has_funds = false;
    
    // Monitor procedure: synchronized access
    public synchronized void deposit(double amount) {
        // Automatic lock acquisition
        if (amount > 0) {
            balance += amount;
            System.out.println("Deposited: " + amount + ", Balance: " + balance);
            has_funds = true;
            notifyAll();  // Signal waiting threads
        }
        // Automatic lock release
    }
    
    // Monitor procedure: withdraw with wait
    public synchronized void withdraw(double amount) throws InterruptedException {
        while (balance < amount) {
            System.out.println("Insufficient funds, waiting...");
            wait();  // Release lock, wait for signal
        }
        balance -= amount;
        System.out.println("Withdrew: " + amount + ", Balance: " + balance);
        if (balance == 0) {
            has_funds = false;
        }
    }
    
    public synchronized double getBalance() {
        return balance;
    }
}

public class MonitorDemo {
    public static void main(String[] args) {
        BankAccount account = new BankAccount();
        
        // Thread trying to withdraw
        Thread withdrawThread = new Thread(() -> {
            try {
                System.out.println("Attempting to withdraw 500...");
                account.withdraw(500);  // Will wait
            } catch (InterruptedException e) {}
        });
        
        // Thread depositing funds
        Thread depositThread = new Thread(() -> {
            try {
                Thread.sleep(2000);
                account.deposit(500);  // Signals withdrawThread
            } catch (InterruptedException e) {}
        });
        
        withdrawThread.start();
        depositThread.start();
    }
}

/* Output:
Attempting to withdraw 500...
Insufficient funds, waiting...
Deposited: 500, Balance: 500
Withdrew: 500, Balance: 0
*/
```

**Monitor vs Semaphore Comparison:**

| Aspect | Semaphore | Monitor |
|--------|-----------|---------|
| **Abstraction Level** | Low-level | High-level |
| **Lock Management** | Manual wait/signal | Automatic |
| **Data Protection** | Separate mechanism | Integrated |
| **Mutual Exclusion** | Programmer responsibility | Automatic |
| **Condition Variables** | Separate mechanism | Built-in |
| **Error Prone** | Easy to forget signal | Less error-prone |
| **Fairness** | No guarantees | FIFO typically |
| **Ease of Use** | Difficult for complex | Natural for OO |

**Side-by-Side Comparison:**

**Semaphore Approach:**

```java
class Counter {
    private int count = 0;
    private Semaphore sem = new Semaphore(1);
    
    public void increment() throws InterruptedException {
        sem.wait();         // Programmer must call
        count++;
        sem.signal();       // Programmer must call
    }
    
    public void decrement() throws InterruptedException {
        sem.wait();         // Programmer must call
        count--;
        sem.signal();       // Programmer must call
    }
}
```

**Monitor Approach (Java):**

```java
class Counter {
    private int count = 0;
    
    public synchronized void increment() {
        // Automatic locking!
        count++;
        // Automatic unlocking!
    }
    
    public synchronized void decrement() {
        // Automatic locking!
        count--;
        // Automatic unlocking!
    }
}
```

**Hoare vs Mesa Semantics:**

Two flavors of monitors differ in signaling:

**Hoare Semantics:**
```
When signal() called:
  - Signaler suspends immediately
  - Signaled process runs right away
  - Signaler continues after signaled process waits
  
Guarantees: Signal effect seen immediately
Overhead: More context switches
```

**Mesa Semantics (Java default):**
```
When notifyAll() called:
  - Signaler continues to completion
  - Signals processed when signaler releases lock
  - Awakened threads compete for lock
  
Guarantees: Signal effect seen eventually
Overhead: Fewer context switches

Note: Must use while() not if() for condition check:
  synchronized void withdraw(int amount) 
      throws InterruptedException {
    while (balance < amount)  // WHILE, not IF
        wait();
    balance -= amount;
  }
```

**Monitor Execution Timeline:**

```
Time | Process 1        | Process 2        | Monitor Lock | Action
-----|------------------|------------------|-----|-----
1    | enter()          |                  | P1   | P1 acquired lock
2    | reading data     |                  | P1   | P2 waiting
3    | wait()           |                  | FREE | P1 released lock
4    | waiting...       | enter()          | P2   | P2 acquired lock
5    | waiting...       | modifying data   | P2   | P1 still waiting
6    | waiting...       | signal()         | P2   | Notifies P1
7    | waiting...       | exit()           | FREE | P2 released lock
8    | (woken up)       |                  | P1   | P1 reacquired lock
9    | recheck cond     |                  | P1   | P1 continues
10   | exit()           |                  | FREE | P1 released lock
```

**Advantages of Monitors:**

✓ Automatic mutual exclusion (can't forget)
✓ Encapsulation of data + synchronization
✓ Higher-level abstraction (clearer intent)
✓ Natural for object-oriented programming
✓ Condition variables built-in
✓ Less prone to synchronization errors

**Disadvantages of Monitors:**

✗ Not suitable for all synchronization problems
✗ Limited control compared to semaphores
✗ May have overhead (automatic locking)
✗ Not good for multi-level hierarchies

**Monitor Best Practices:**

```
1. Keep monitor procedures short
   - Minimize time holding lock
   
2. Use while() for condition checks (Mesa semantics)
   synchronized void method() throws InterruptedException {
       while (!condition)
           wait();
   }
   
3. Use notifyAll() instead of notify()
   - notify() wakes only one thread
   - notifyAll() wakes all (safer)
   
4. Always release locks
   - Use try-finally if not synchronized
   - Or use synchronized keyword
```

## Q6: Message Passing

**Question:** Explain message passing as an alternative to shared memory. Compare synchronous vs asynchronous message passing with examples.

### Answer:

**Message Passing Paradigm:**

Instead of sharing memory and synchronizing access, processes communicate by:
- **Sending messages**: One process sends data to another
- **Receiving messages**: Process waits for data from sender
- **No shared memory**: Processes don't access same variables
- **Encapsulation**: Each process has private memory

**Two Models:**

**1. Synchronous Message Passing (Blocking):**

```
Sender blocks until receiver accepts message
Receiver blocks until message arrives

Timeline:
  Sender: send(msg) → BLOCKED until received
  Receiver: receive() → BLOCKED until message arrives
  Message arrives: Both unblock, continue
```

**Example: Phone Call (Synchronous)**

```java
// Receiver
public void receiveCall(String caller) {
    System.out.println("Receiving call from " + caller);
    // Blocks here until someone calls
    String message = receive();  // Blocks!
    System.out.println("Message: " + message);
}

// Sender
public void makeCall(String recipient, String message) {
    System.out.println("Calling " + recipient);
    send(recipient, message);  // Blocks until received!
    System.out.println("Call completed");
}

Timeline:
  Sender: send() → BLOCKED
          (waiting for receiver to get message)
  Receiver: receive() → BLOCKED
            (waiting for message to arrive)
  Message transferred
  Both unblock and continue
```

**Synchronous Advantages:**
✓ Guaranteed delivery
✓ Simpler reasoning (no buffering)
✓ Automatic synchronization

**Synchronous Disadvantages:**
✗ Performance penalty (blocking)
✗ Sender must wait for receiver readiness

**2. Asynchronous Message Passing (Non-blocking):**

```
Sender immediately returns after sending
Message stored in mailbox/queue
Receiver retrieves message when ready

Timeline:
  Sender: send(msg) → Returns immediately
  Message: Stored in queue
  Receiver: receive() → Gets from queue (or waits if empty)
```

**Example: Email (Asynchronous)**

```java
// Sender - non-blocking
public void sendEmail(String to, String message) {
    System.out.println("Sending email to " + to);
    mailbox.add(new Message(to, message));  // Add to queue, don't wait
    System.out.println("Email sent (queued)");
    // Returns immediately!
}

// Receiver - gets when ready
public void checkEmail() {
    System.out.println("Checking email...");
    while (true) {
        Message msg = mailbox.poll();  // Get from queue
        if (msg != null) {
            System.out.println("New email: " + msg.content);
        } else {
            System.out.println("No emails");
            break;
        }
    }
}

Timeline:
  Sender: send() → Returns immediately
  Message: Queued [msg1, msg2, msg3]
  Receiver: receive() → Gets msg1 from queue
  Sender continues (not blocked)
  Receiver processes messages at own pace
```

**Asynchronous Advantages:**
✓ Non-blocking (high performance)
✓ Sender not delayed by receiver
✓ Buffering allows decoupling

**Asynchronous Disadvantages:**
✗ Harder to reason about (timing issues)
✗ Message loss possible (if buffer full)
✗ Delivery not guaranteed

**Comparison Table:**

| Aspect | Synchronous | Asynchronous |
|--------|-------------|--------------|
| **Blocking** | Sender and receiver block | Non-blocking |
| **Buffering** | No queue needed | Queue required |
| **Delivery** | Guaranteed | Not guaranteed |
| **Performance** | May wait | Responsive |
| **Complexity** | Simple reasoning | Complex timing |
| **Use Case** | Request-response | Fire-and-forget |
| **Example** | Phone call | Email |

**Real-World Example: Client-Server**

**Synchronous RPC (Remote Procedure Call):**

```java
// Client
public void clientTask() {
    System.out.println("Sending request...");
    response = server.request(data);    // BLOCKS here!
    System.out.println("Got response: " + response);
    // Can't do anything until response arrives
}

// Server
public Response handleRequest(Request req) {
    System.out.println("Processing request...");
    Thread.sleep(1000);  // Simulate processing
    return new Response("Done");
}

Timeline:
  Client: request() → BLOCKED for 1 second
  Server: processing...
  Server: response sent
  Client: unblocks, continues
```

**Asynchronous Message Passing:**

```java
// Client - non-blocking
public void clientTask() {
    System.out.println("Sending request...");
    server.requestAsync(data, callback);  // Returns immediately!
    System.out.println("Request sent");
    // Can do other work while waiting
}

// Callback - invoked when response arrives
public void onResponseReceived(Response response) {
    System.out.println("Got response: " + response);
}

// Server
public void handleRequest(Request req, Callback cb) {
    new Thread(() -> {
        Thread.sleep(1000);  // Simulate processing
        cb.callback(new Response("Done"));  // Invoke callback
    }).start();
}

Timeline:
  Client: requestAsync() → Returns immediately
  Client: does other work...
  Server: processing...
  Server: callback invoked
  Client: response handled
```

**Actor Model Example (Scala/Akka - Asynchronous):**

```scala
// Actor receives messages asynchronously
class Printer extends Actor {
    def receive = {
        case msg: String => 
            println("Received: " + msg)
        case number: Int => 
            println("Number: " + number)
    }
}

// Sending messages (non-blocking)
printer ! "Hello"      // Fire and forget
printer ! 42           // Pattern matched

Timeline:
  Sender: ! "Hello" → Returns immediately
  Message: Queued in actor's mailbox
  Actor: Processes when ready
  Sender: Continues without blocking
```

**Hybrid: Synchronous over Asynchronous (Future/Promise)**

```java
// Send asynchronously, but wait for result when needed
Future<Response> futureResponse = server.requestAsync(data);

// Do other work
doOtherWork();

// Wait for result only when needed
Response response = futureResponse.get(5, TimeUnit.SECONDS);  // Blocks here if not ready
```

**Summary:**

```
Synchronous: send(msg) → receive() → both unblock
  Used when: Tight coupling, immediate response needed
  Example: Function calls, request-response

Asynchronous: send(msg) → queue → receive() later
  Used when: Loose coupling, fire-and-forget
  Example: Event systems, actor models
  
Best Practice: Use async when possible for responsiveness,
               Sync for critical request-response patterns
```

## Q7: Data Parallelism

**Question:** Explain data parallelism with an example of parallel image blur filter. Show how same operation is applied to multiple data elements.

### Answer:

**Data Parallelism:**

Data parallelism applies **same operation** to multiple data elements **in parallel**:
- Operation: Function to apply (e.g., blur)
- Data: Partitioned across processors
- Goal: Speedup through simultaneous computation

**Key Concept:**

```
Single-Threaded:
  data[0] → operation → result[0]
  data[1] → operation → result[1]
  data[2] → operation → result[2]
  data[3] → operation → result[3]
  
Data-Parallel (4 threads):
  data[0,1,2,3] → operation (all parallel) → result[0,1,2,3]
  Time: Linear time / 4 (roughly)
```

**Example: Image Blur Filter**

Original approach (sequential):

```java
// Naive: Process each pixel sequentially
public int[][] blurImage(int[][] image) {
    int h = image.length;
    int w = image[0].length;
    int[][] result = new int[h][w];
    
    for (int y = 0; y < h; y++) {
        for (int x = 0; x < w; x++) {
            result[y][x] = getBlurredPixel(image, x, y);
        }
    }
    return result;
}

public int getBlurredPixel(int[][] image, int x, int y) {
    int sum = 0;
    int count = 0;
    // Sum 3x3 neighborhood
    for (int dy = -1; dy <= 1; dy++) {
        for (int dx = -1; dx <= 1; dx++) {
            int ny = y + dy;
            int nx = x + dx;
            if (ny >= 0 && ny < image.length && nx >= 0 && nx < image[0].length) {
                sum += image[ny][nx];
                count++;
            }
        }
    }
    return sum / count;
}

// For 1080p image (1920x1080 = 2M pixels): ~2M blur operations sequential
```

**Data-Parallel Approach (Java Parallel Streams):**

```java
// Parallel: Process multiple pixels simultaneously
public int[][] blurImageParallel(int[][] image) {
    int h = image.length;
    int w = image[0].length;
    int[][] result = new int[h][w];
    
    // Partition data: each thread handles subset of pixels
    IntStream.range(0, h).parallel().forEach(y -> {
        for (int x = 0; x < w; x++) {
            result[y][x] = getBlurredPixel(image, x, y);
        }
    });
    
    return result;
}

// 4 cores: Each handles ~500K pixels
// Time: ~2M operations / 4 cores = ~500K operations per core
```

**Data Partitioning Diagram:**

```
Sequential (1 thread):
  Thread 1: |████████████████| (all rows)

Data-Parallel (4 threads):
  Thread 1: |████| (rows 0-269)
  Thread 2: |████| (rows 270-539)
  Thread 3: |████| (rows 540-809)
  Thread 4: |████| (rows 810-1079)
  
  All threads work simultaneously!
```

**Advanced Example: OpenMP (C/C++ parallel directive)**

```c
#include <omp.h>

int blur_image(int image[HEIGHT][WIDTH], int result[HEIGHT][WIDTH]) {
    // Parallel loop: distribute iterations across threads
    #pragma omp parallel for collapse(2)
    for (int y = 0; y < HEIGHT; y++) {
        for (int x = 0; x < WIDTH; x++) {
            result[y][x] = get_blurred_pixel(image, x, y);
        }
    }
    return 0;
}

// #pragma omp parallel for:
//   - Automatically distributes loop iterations
//   - Each thread gets subset of iterations
//   - Synchronizes at end (implicit barrier)
```

**OpenMP Execution Model:**

```
Master Thread: Encounters #pragma
              → Creates thread pool
              → Distributes iterations

Thread Pool:
  Thread 1: Process y=[0..269]
  Thread 2: Process y=[270..539]
  Thread 3: Process y=[540..809]
  Thread 4: Process y=[810..1079]

Master Thread: Waits at barrier
              → All threads done
              → Continues
```

**GPU Data Parallelism (CUDA):**

```cuda
// Apply blur to millions of pixels on GPU (thousands of cores!)
__global__ void blur_kernel(int* image, int* result, int width, int height) {
    int x = blockIdx.x * blockDim.x + threadIdx.x;
    int y = blockIdx.y * blockDim.y + threadIdx.y;
    
    if (x < width && y < height) {
        // Each thread processes ONE pixel (massively parallel!)
        result[y*width + x] = get_blurred_pixel(image, x, y, width, height);
    }
}

// Launch: 1920x1080 blocks, each with 32x32 threads = millions of parallel threads!
```

**Performance Comparison:**

```
Image: 1920x1080 pixels (2M pixels)
Blur kernel: ~50 operations per pixel

Sequential (1 core):
  Time = 2M pixels × 50 ops = 100M operations
       = 100M ops / 1 core @ 1 GHz = 0.1 seconds

Data-Parallel (4 cores):
  Time = 2M pixels × 50 ops / 4 cores = 25M ops per core
       = 25M ops / 1 core @ 1 GHz = 0.025 seconds
  Speedup: ~4x

GPU (2000 cores):
  Time = 2M pixels × 50 ops / 2000 cores = 50K ops per core
       = 50K ops / 1 core @ 1 GHz = 0.00005 seconds
  Speedup: ~2000x
```

**Types of Data Parallelism:**

| Type | Example | Ideal For |
|------|---------|-----------|
| **Embarrassingly Parallel** | Image blur | Independent operations |
| **Map** | Apply function to each element | Transformations |
| **Reduce** | Sum all elements | Aggregations |
| **Scan** | Cumulative sum | Prefix operations |
| **Stencil** | Pixel neighborhood | Scientific computing |

**Stencil Pattern (Common in Data Parallelism):**

```
3x3 Stencil (blur):
  [a][b][c]
  [d][P][e]    → output = (a+b+c+d+P+e+f+g+h)/9
  [f][g][h]

Each pixel P uses fixed pattern from neighbors
Applied to all pixels in parallel
```

**Code: Stencil with Java Streams**

```java
public int[][] applyStencil(int[][] input) {
    int h = input.length, w = input[0].length;
    int[][] output = new int[h][w];
    
    IntStream.range(1, h-1).parallel().forEach(y -> {
        for (int x = 1; x < w-1; x++) {
            int sum = 0;
            for (int dy = -1; dy <= 1; dy++) {
                for (int dx = -1; dx <= 1; dx++) {
                    sum += input[y+dy][x+dx];
                }
            }
            output[y][x] = sum / 9;
        }
    });
    return output;
}
```

**Requirements for Effective Data Parallelism:**

✓ Many independent operations (high parallelism)
✓ Same operation on different data (regular)
✓ Minimal communication/synchronization
✓ Sufficient computation to justify overhead

**Limitations:**

✗ Not suitable for irregular operations
✗ Synchronization overhead can dominate
✗ Memory bandwidth may be bottleneck
✗ Hard to debug with thousands of threads

**Data Parallelism vs Task Parallelism:**

```
Data Parallelism:
  Same operation on many data elements
  Example: Blur 2M pixels in parallel
  Pattern: for(each pixel) blur(pixel)

Task Parallelism:
  Different operations on same/different data
  Example: Sort, filter, and aggregate simultaneously
  Pattern: thread1.sort(); thread2.filter(); thread3.aggregate()
```

## Q8: Context Switching

**Question:** Explain context switching overhead and its impact on CPU throughput. Show timeline with 3 processes.

### Answer:

**Context Switch Definition:**

Context switch is the process of:
1. Saving current process state (registers, program counter, memory map)
2. Removing process from CPU
3. Loading next process state
4. Resuming next process execution

**Context = Process State:**

```
Context includes:
  - CPU registers (EAX, EBX, ESP, etc.)
  - Program Counter (where in code?)
  - Stack pointer
  - Memory management info
  - Open file handles
  - Page table
  - Process status (blocked/ready)
```

**When Does Context Switching Occur?**

1. **Time Slice Expires**: Round-robin scheduling (Time Quantum = 10ms)
2. **I/O Operation**: Process blocks (disk read, network, etc.)
3. **Interrupt**: Hardware interrupt (timer, I/O done)
4. **System Call**: Kernel mode required
5. **Higher Priority**: Preemption

**Context Switch Timeline (3 Processes):**

```
Process 1: Compute 50ms
Process 2: Compute 50ms  
Process 3: Compute 50ms
Time Quantum: 10ms (each process gets 10ms per turn)

Timeline:
────────────────────────────────────────────────────────
Time | CPU Activity         | What Happens
────────────────────────────────────────────────────────
0-9  | P1 running           | Computes for 9ms
9    | Timer interrupt      | P1 gets preempted
9-1  | Context switch P1→P2 | Save P1 state, Load P2 state (1ms)
10   | P2 running           | Starts execution
10-19| P2 running           | Computes for 9ms
19   | Timer interrupt      | P2 preempted
19-20| Context switch P2→P3 | Save P2, Load P3 (1ms)
20-29| P3 running           | Computes for 9ms
29   | Timer interrupt      | P3 preempted
29-30| Context switch P3→P1 | Save P3, Load P1 (1ms)
30-39| P1 running           | Resumes from where saved
...  | Continues...         | Cycle repeats
────────────────────────────────────────────────────────
```

**Overhead Analysis:**

```
Useful Work vs Overhead per cycle:

Per Context Switch:
  - Useful computation: 9ms
  - Context switch overhead: 1ms
  - Overhead percentage: 1/10 = 10%

With 3 processes cycling:
  Total time for 1 cycle: 30ms
    - Useful work: 27ms (3 × 9ms)
    - Context switches: 3 × 1ms = 3ms
  Efficiency: 27/30 = 90%

If time quantum = 1ms:
    - Useful work: 0ms (1 - 1ms overhead = 0!)
    - Context switches: 30 × 1ms = 30ms
  Efficiency: 0/30 = 0% ✗ WORST CASE!
```

**Context Switch Timing Diagram:**

```
Without Context Switching (1 process):
  P1: |████████████████████████| 150ms
  CPU Utilization: 100%

With Context Switching (3 processes, 10ms quantum):
  P1: |██|    |██|    |██|
  P2:    |██|    |██|    |██|
  P3:       |██|    |██|    |██|
  CS: ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓
  
  Context Switch overhead at each arrow (1ms each)
  Total useful: 150 - 15 = 135ms
  Total time: 150ms
  Efficiency: 135/150 = 90%
```

**Cost of Context Switch:**

```
CPU Cycles Wasted (on modern CPU @ 3 GHz):

1. Save registers (user mode):       ~10 cycles
2. Kernel mode transition:           ~50 cycles
3. Context switch routine:          ~100 cycles
4. TLB (Translation Lookaside Buffer) flush: ~100 cycles
5. Cache flush (partially):          ~200 cycles

Total: ~500 cycles = 0.17 microseconds

But cache-related misses cause real overhead:
  - L1 cache miss: +4 cycles
  - L2 cache miss: +10 cycles
  - L3 cache miss: +40 cycles
  - Main memory: +200 cycles

Realistic overhead: 1-10 microseconds (or more!)
Modern systems: 1-10 ms typical context switch time
```

**Impact on Throughput:**

**Scenario: 4 processes, 1 CPU core, 10ms quantum**

```
Sequential (no multiplexing):
  P1: 0-50ms ──→ P2: 50-100ms ──→ P3: 100-150ms ──→ P4: 150-200ms
  Total: 200ms
  Overhead: 0ms
  Efficiency: 100%

Interleaved (10ms quantum):
  P1: 0-10 ──(CS)─→ P2: 11-21 ──(CS)─→ P3: 22-32 ──(CS)─→ P4: 33-43 ──(CS)─→
  P1: 44-54 ──(CS)─→ ... (cycle continues)
  
  CS overhead: 4 processes × 5 rounds × 1ms = 20ms
  Total time: ~220ms (instead of 200ms)
  Lost throughput: 20ms / 220ms ≈ 9% efficiency loss

More processes (8 processes):
  CS overhead: More frequent context switches
  Total time: ~240ms
  Lost throughput: ~40ms / 240ms ≈ 17% efficiency loss
```

**Throughput with Varying Context Switch Overhead:**

```
Context Switch | Time Quantum | Total Time | Overhead | Efficiency
    0.5ms      |     10ms     |   205ms    |   5%     |   95%
    1ms        |     10ms     |   210ms    |   10%    |   90%
    2ms        |     10ms     |   220ms    |   20%    |   80%
    5ms        |     10ms     |   250ms    |   50%    |   50%
    10ms       |     10ms     |   300ms    |   100%   |   0%
```

**Trade-offs with Context Switching:**

```
More Context Switches (smaller time quantum):
  ✓ Better responsiveness (interactive)
  ✓ Fairness (everyone gets turns)
  ✗ More overhead
  ✗ Lower throughput

Fewer Context Switches (larger time quantum):
  ✓ Higher throughput
  ✓ Less overhead
  ✗ Poor responsiveness
  ✗ Unfair to shorter jobs
```

**Real-World Example:**

```
Linux kernel context switch time:
  - Measured: ~1-10 microseconds
  - But cache effects can add 100x
  - Total effective: ~1ms

Web server with 1000 concurrent connections:
  - Context switches: Every millisecond (approx)
  - Overhead: Significant but manageable
  - Optimization: Use epoll() to avoid per-thread context switches

Gaming at 60 FPS:
  - Frame time: 16.7ms
  - Context switches: Even small overhead noticeable
  - Optimization: Pin threads to cores, minimize switching
```

**Minimizing Context Switch Overhead:**

```
1. Reduce number of processes
   - Use async I/O instead of threads
   - Process pool instead of thread per request

2. Increase time quantum
   - But hurts responsiveness

3. Use multi-core systems
   - Each core has own process (no switching!)
   - Each core: private L1/L2 cache (cache locality)

4. CPU Affinity
   - Pin thread to specific core
   - Reduces cache invalidation
   - Linux: taskset, sched_setaffinity()

5. Avoid I/O in critical section
   - I/O blocks, forcing context switch
   - Keep computations in critical path

6. Use epoll/select for I/O (async)
   - One thread handles many connections
   - No context switch per connection
```

**Performance Optimization Example:**

```
Before (per-thread model):
  Client 1 ─┐
  Client 2 ├─→ [Thread 1, Thread 2, Thread 3, Thread 4]
  Client 3 ├─   High context switching!
  Client 4 ┘

After (async I/O model):
  Client 1 ┐
  Client 2 ├─→ [Single Event Loop + epoll()]
  Client 3 ├─   Minimal context switching!
  Client 4 ┘

Context switches: 100s per second → 10s per second
```

**Conclusion:**

Context switching is necessary for multiplexing but adds measurable overhead. Modern CPUs can execute billions of instructions per second, so even microsecond-scale overhead is significant. Well-designed systems minimize context switches through:
- Fewer, longer-running tasks
- Asynchronous I/O
- Multi-core parallelism
- Careful scheduling

## Q9: Actor Model

**Question:** Explain the Actor Model for concurrent programming with an example of account transfers. Show message passing and state isolation.

### Answer:

**Actor Model:**

The Actor Model is a concurrent computation model where:
- **Actors** are independent, isolated entities
- **State** is private (no shared memory)
- **Communication** via asynchronous message passing
- **Concurrency** is inherent (all actors can run in parallel)
- **Scalability** is inherent (thousands of actors)

**Core Principles:**

```
1. Encapsulation: Each actor has private state
2. Locality: No remote state access
3. Asynchrony: Messages are non-blocking
4. Isolation: Actors don't interfere with each other
5. Recoverability: Failed actors can be restarted
```

**Example: Bank Account Transfers**

Three actors: AccountA, AccountB, Bank Supervisor

```
Actor: Account_A
  State: balance = 1000
  Messages: deposit(amount), withdraw(amount)
  
Actor: Account_B
  State: balance = 500
  Messages: deposit(amount), withdraw(amount)

Actor: Bank (Supervisor)
  Coordinates transfers
  Messages: transfer(from, to, amount)
```

**Actors Diagram:**

```
┌──────────────────┐         ┌──────────────────┐
│   Account_A      │         │   Account_B      │
│  balance: 1000   │         │  balance: 500    │
└────────┬─────────┘         └────────┬─────────┘
         │                            │
         └─────────┬──────────────────┘
                   │
            ┌──────▼─────────┐
            │   Bank Actor   │
            │  Coordinator   │
            └────────────────┘
            
  Messages flow asynchronously via mailboxes
```

**Java/Akka Implementation:**

```java
import akka.actor.AbstractActor;
import akka.actor.ActorRef;
import akka.actor.ActorSystem;
import akka.actor.Props;

// Message classes (immutable - good practice)
public static class DepositMessage {
    public final double amount;
    public DepositMessage(double amount) {
        this.amount = amount;
    }
}

public static class WithdrawMessage {
    public final double amount;
    public final ActorRef replyTo;
    public WithdrawMessage(double amount, ActorRef replyTo) {
        this.amount = amount;
        this.replyTo = replyTo;
    }
}

public static class TransferMessage {
    public final ActorRef from;
    public final ActorRef to;
    public final double amount;
    public TransferMessage(ActorRef from, ActorRef to, double amount) {
        this.from = from;
        this.to = to;
        this.amount = amount;
    }
}

// Account Actor
public static class AccountActor extends AbstractActor {
    private double balance;
    private String name;
    
    public AccountActor(String name, double initialBalance) {
        this.name = name;
        this.balance = initialBalance;
    }
    
    @Override
    public Receive createReceive() {
        return receiveBuilder()
            .match(DepositMessage.class, msg -> {
                balance += msg.amount;
                System.out.println(name + " deposited " + msg.amount + 
                                 ", new balance: " + balance);
            })
            .match(WithdrawMessage.class, msg -> {
                if (balance >= msg.amount) {
                    balance -= msg.amount;
                    System.out.println(name + " withdrew " + msg.amount + 
                                     ", new balance: " + balance);
                    msg.replyTo.tell(new DepositMessage(msg.amount), getSelf());
                } else {
                    System.out.println(name + " insufficient funds");
                }
            })
            .build();
    }
}

// Bank Coordinator Actor
public static class BankActor extends AbstractActor {
    @Override
    public Receive createReceive() {
        return receiveBuilder()
            .match(TransferMessage.class, msg -> {
                System.out.println("Transferring " + msg.amount + 
                                 " from " + msg.from + " to " + msg.to);
                msg.from.tell(new WithdrawMessage(msg.amount, msg.to), getSelf());
            })
            .build();
    }
}

// Main - Create actors and send messages
public static void main(String[] args) throws Exception {
    ActorSystem system = ActorSystem.create("BankSystem");
    
    // Create account actors
    ActorRef accountA = system.actorOf(Props.create(AccountActor.class, 
        "Account_A", 1000.0), "accountA");
    ActorRef accountB = system.actorOf(Props.create(AccountActor.class, 
        "Account_B", 500.0), "accountB");
    
    // Create bank supervisor
    ActorRef bank = system.actorOf(Props.create(BankActor.class), "bank");
    
    // Send transfer messages (non-blocking, asynchronous)
    bank.tell(new TransferMessage(accountA, accountB, 200), ActorRef.noSender());
    bank.tell(new TransferMessage(accountB, accountA, 100), ActorRef.noSender());
    
    Thread.sleep(2000);  // Wait for processing
    system.terminate();
}

/* Output (order may vary):
Transferring 200 from Actor[akka://...] to Actor[akka://...]
Transferring 100 from Actor[akka://...] to Actor[akka://...]
Account_A withdrew 200, new balance: 800
Account_B deposited 200, new balance: 700
Account_B withdrew 100, new balance: 600
Account_A deposited 100, new balance: 900
*/
```

**Message Passing Timeline:**

```
Time | Account_A     | Mailbox_A | Bank | Mailbox_B | Account_B
-----|---------------|-----------|------|-----------|----------
0    | idle          | []        |      | []        | idle
1    | idle          | []        | msg1 | []        | idle
2    | Process msg1  | []        |      | msg2      | idle
3    | Execute       | []        |      | Process   | Execute
4    | withdraw 200  | []        |      | msg2      | idle
5    | New balance:  | msg_reply | msg2 | [msg2]    | idle
6    | 800           |           |      | Process   | idle
7    |               |           |      | deposit   | Execute
8    |               |           |      |           | balance: 700

Each actor processes ONE message at a time (serialized access to its state)
No race conditions!
```

**Actor Model vs Shared Memory:**

| Aspect | Actor Model | Shared Memory |
|--------|------------|---------------|
| **State** | Private | Shared |
| **Access** | Message passing | Direct access |
| **Synchronization** | Built-in (queues) | Manual (locks) |
| **Race conditions** | Impossible | Common |
| **Deadlocks** | Rare | Common |
| **Scalability** | Excellent | Limited |
| **Complexity** | Higher (async) | Lower (sync) |

**Advantages of Actor Model:**

✓ No race conditions (private state)
✓ No deadlocks (async messages)
✓ Scalable (thousands of actors)
✓ Resilient (supervision hierarchies)
✓ Location transparent (remote actors)
✓ Natural fit for event systems

**Disadvantages:**

✗ Asynchronous (harder to reason about)
✗ No guaranteed order (message reordering possible)
✗ Eventual consistency (delays in state sync)
✗ Message loss possible (in distributed systems)
✗ Higher latency than direct access

**State Isolation Guarantee:**

```
Actor A (Bank Account):
  private balance = 1000    // ONLY Account A can access
  
  onReceive(DepositMsg msg) {
    balance += msg.amount;  // Safe! No other actor can modify
  }

Impossible Race Condition:
  Two threads accessing same balance:
    Thread 1: read balance (1000) ← Race!
    Thread 2: read balance (1000)
    Thread 1: write 1100
    Thread 2: write 1050       ← Lost update!
    
  With actors: Each message processed sequentially
  No race condition possible!
```

**Real-World Example: Erlang Fault-Tolerant System**

```erlang
% Account process
account(Balance) ->
    receive
        {deposit, Amount} ->
            NewBalance = Balance + Amount,
            account(NewBalance);
        {withdraw, Amount} ->
            NewBalance = Balance - Amount,
            account(NewBalance);
        {get_balance, Caller} ->
            Caller ! {balance, Balance},
            account(Balance)
    end.

% Supervisor restarts failed account
supervise_account() ->
    spawn_link(fun() -> account(1000) end),
    receive
        {'EXIT', _Pid, _Reason} ->
            % Account crashed, restart
            supervise_account()
    end.
```

**Scalability Example:**

```
Shared Memory (Threads):
  200 accounts × 200 threads = HIGH contention
  Lock conflicts, context switching, poor performance
  
Actor Model:
  200 actors × 200 concurrent operations
  Each actor independent, no contention
  Scales smoothly to thousands of actors
```

**When to Use Actor Model:**

```
✓ High concurrency (many concurrent entities)
✓ Distributed systems (location transparency)
✓ Fault-tolerance needed (supervision)
✓ Event-driven systems
✓ Asynchronous workflows

✗ Real-time with strict latency (async overhead)
✗ Simple synchronous code (overkill)
✗ Tight performance requirements
✗ Shared memory algorithms (difficult to adapt)
```

**Conclusion:**

The Actor Model provides a simpler, safer alternative to shared-memory concurrency. By eliminating shared state and using asynchronous message passing, it avoids race conditions and deadlocks inherent in thread-based programming. Frameworks like Akka (Java/Scala) and Erlang/OTP prove this model's effectiveness at scale.

## Q10: Producer-Consumer (Ada select statement)

**Question:** Explain producer-consumer problem with Ada select statement. Show guarded communication and fair scheduling.

### Answer:

**Producer-Consumer Problem:**

Classic concurrent programming scenario:
- **Producer**: Generates data, puts in buffer
- **Consumer**: Takes data from buffer, processes
- **Buffer**: Bounded size (e.g., 5 items max)
- **Constraints**:
  - Producer blocks if buffer full
  - Consumer blocks if buffer empty
  - Both must synchronize

**Ada Implementation (Rendezvous Model):**

Ada uses **tasks** (lightweight processes) and **select** (guarded communication):

```ada
-- Producer-Consumer using Ada tasks

with Ada.Text_IO; use Ada.Text_IO;

package ProducerConsumer is
    task type Buffer_Manager is
        entry Put(Item : Integer);
        entry Get(Item : out Integer);
    end Buffer_Manager;
end ProducerConsumer;

package body ProducerConsumer is
    task body Buffer_Manager is
        MAX_SIZE : constant := 5;
        Items : array (1 .. MAX_SIZE) of Integer;
        Count : Integer := 0;
        In_Ptr : Integer := 1;
        Out_Ptr : Integer := 1;
    begin
        -- Main event loop (select statement)
        loop
            select
                -- Accept from producer (only if buffer not full)
                when Count < MAX_SIZE =>
                    accept Put(Item : Integer) do
                        Items(In_Ptr) := Item;
                        Put_Line("Produced: " & Integer'Image(Item) & 
                                 " (Buffer: " & Integer'Image(Count+1) & "/" & 
                                 Integer'Image(MAX_SIZE) & ")");
                    end Put;
                    In_Ptr := (In_Ptr mod MAX_SIZE) + 1;
                    Count := Count + 1;
            or
                -- Accept from consumer (only if buffer not empty)
                when Count > 0 =>
                    accept Get(Item : out Integer) do
                        Item := Items(Out_Ptr);
                        Put_Line("Consumed: " & Integer'Image(Item) & 
                                 " (Buffer: " & Integer'Image(Count-1) & "/" & 
                                 Integer'Image(MAX_SIZE) & ")");
                    end Get;
                    Out_Ptr := (Out_Ptr mod MAX_SIZE) + 1;
                    Count := Count - 1;
            end select;
        end loop;
    end Buffer_Manager;
end ProducerConsumer;

-- Producer task
task type Producer is
end Producer;

task body Producer is
    Buffer : Buffer_Manager;
begin
    for I in 1 .. 10 loop
        Buffer.Put(I * 10);
        delay 0.5;  -- Simulate production time
    end loop;
end Producer;

-- Consumer task
task type Consumer is
end Consumer;

task body Consumer is
    Buffer : Buffer_Manager;
    Value : Integer;
begin
    for I in 1 .. 10 loop
        Buffer.Get(Value);
        delay 1.0;  -- Simulate consumption time (slower)
    end loop;
end Consumer;

-- Main program
procedure Main is
    P : Producer;
    C : Consumer;
begin
    null;  -- Tasks run concurrently
end Main;
```

**Ada select Statement Semantics:**

```
select
    when CONDITION_1 =>
        accept ENTRY_1 do
            -- Handle entry_1 call
        end;
    or
        when CONDITION_2 =>
        accept ENTRY_2 do
            -- Handle entry_2 call
        end;
or
    delay TIMEOUT;
        -- Handle timeout (optional)
end select;

Semantics:
  1. Evaluate all conditions
  2. For each true condition, entry is open to callers
  3. Wait for first caller on any open entry
  4. Execute corresponding handler
  5. Loop (go back to select)
```

**Execution Timeline (Ada Producer-Consumer):**

```
Producer speed: 1 item per 500ms (fast)
Consumer speed: 1 item per 1000ms (slow)
Buffer size: 5 items

Time  | Event              | Buffer State | Blocked?
------|-------------------|--------------|----------
0ms   | Produce 10        | [10]         | No
500ms | Produce 20        | [10,20]      | No
1000ms| Consume 10        | [20]         | No
1000ms| Produce 30        | [20,30]      | No
1500ms| Produce 40        | [20,30,40]   | No
2000ms| Consume 20        | [30,40]      | No
2000ms| Produce 50        | [30,40,50]   | No
2500ms| Produce 60        | [30,40,50,60]| No
3000ms| Consume 30        | [40,50,60]   | No
3000ms| Produce 70        | [40,50,60,70]| No
3500ms| Produce 80        | [40,50,60,70,80] | No
4000ms| Consume 40        | [50,60,70,80]| No
4000ms| Produce 90        | [50,60,70,80,90] | No
4500ms| Produce 100       | BUFFER FULL! | BLOCKED!
       | Producer waits    | [50,60,70,80,90] | YES
5000ms| Consume 50        | [60,70,80,90]| No
5000ms| Produce 100       | [60,70,80,90,100] | UNBLOCKED
```

**Guarded Communication Diagram:**

```
Ada Select with Guards:

Iteration 1 (Buffer empty, has items):
  select
      when Count < 5 => accept Put  ← Open (not full)
  or
      when Count > 0 => accept Get  ← Open (has data)
  end
  
  Producer calls Put(10) first
  ✓ Put handler executes

Iteration 2 (Buffer has 1 item):
  select
      when Count < 5 => accept Put  ← Open (2 < 5)
  or
      when Count > 0 => accept Get  ← Open (1 > 0)
  end
  
  Both entries open (fair choice)
  
Iteration 3 (Buffer full, has data):
  select
      when Count < 5 => accept Put  ← CLOSED (5 < 5 is false)
  or
      when Count > 0 => accept Get  ← Open (5 > 0)
  end
  
  Only Get open
  Producer waiting on Put is BLOCKED
  Consumer can take items
```

**Guard Conditions Prevent:**

```
Without guards (naive):
  select
      accept Put(Item) do ... end;   -- Always open!
  or
      accept Get(Item) do ... end;   -- Always open!
  end;
  
  Problem: Buffer can overflow or underflow
  
With guards (protected):
  select
      when Count < MAX => accept Put do ... end;
  or
      when Count > 0 => accept Get do ... end;
  end;
  
  Benefit: Impossible to overflow/underflow
```

**Fair Scheduling:**

```
Ada Select provides fairness:

Scenario: Multiple producers waiting, one consumer

Without fairness (some implementations):
  Iteration 1: Consumer consumes from same producer
  Iteration 2: Consumer consumes from same producer
  Iteration 3: Same producer always
  → Other producers starved!

Ada Select (fair):
  Iteration 1: Producer A called
  Iteration 2: Producer B called
  Iteration 3: Producer C called
  Iteration 4: Producer A called (round-robin)
  → All producers get chances
```

**Java Implementation (with Guards via Condition Variables):**

```java
public class BoundedBuffer<T> {
    private Queue<T> buffer = new LinkedList<>();
    private int capacity = 5;
    private Lock lock = new ReentrantLock();
    private Condition notFull = lock.newCondition();
    private Condition notEmpty = lock.newCondition();
    
    public void put(T item) throws InterruptedException {
        lock.lock();
        try {
            while (buffer.size() >= capacity) {  // Guard
                notFull.await();  // Wait if full
            }
            buffer.add(item);
            notEmpty.signal();  // Signal consumer
        } finally {
            lock.unlock();
        }
    }
    
    public T get() throws InterruptedException {
        lock.lock();
        try {
            while (buffer.isEmpty()) {  // Guard
                notEmpty.await();  // Wait if empty
            }
            T item = buffer.remove();
            notFull.signal();  // Signal producer
            return item;
        } finally {
            lock.unlock();
        }
    }
}

// Similar semantics to Ada select:
// Guards (while conditions) ensure valid operations
// Condition variables coordinate synchronization
```

**Comparison: Ada select vs Java Monitors:**

| Aspect | Ada select | Java Monitors |
|--------|-----------|---------------|
| **Syntax** | Declarative | Imperative |
| **Guards** | when condition | while condition |
| **Fairness** | Built-in | Not guaranteed |
| **Simplicity** | Very high | Moderate |
| **Flexibility** | Less | More |
| **Rendezvous** | Synchronous | Asynchronous |

**Advantages of Ada Select:**

✓ Guards enforce validity (can't violate constraints)
✓ Automatic fairness
✓ Clear intent (which entries are open?)
✓ No priority inversion problems
✓ Elegant solution for producer-consumer

**Real-World Application: Traffic Light Controller**

```ada
task type Traffic_Light is
    entry Change;
    entry Query(Color : out Light_Color);
end Traffic_Light;

task body Traffic_Light is
    Current : Light_Color := Red;
begin
    loop
        select
            accept Change do
                case Current is
                    when Red => Current := Green;
                    when Green => Current := Yellow;
                    when Yellow => Current := Red;
                end case;
            end Change;
        or
            accept Query(Color : out Light_Color) do
                Color := Current;
            end Query;
        end select;
    end loop;
end Traffic_Light;

-- Multiple cars can query (read)
-- Traffic controller can change (write)
-- Both operations guarded and fair
```

**When to Use Ada Select:**

```
✓ Bounded buffers / producer-consumer
✓ Server with multiple client types
✓ State machines with guarded transitions
✓ Real-time systems (predictable scheduling)
✓ Safety-critical systems (explicit constraints)

✗ Simple mutex (overkill)
✗ High-frequency communication (overhead)
✗ Distributed systems (rendezvous needs shared address space)
```

**Conclusion:**

Ada's select statement provides a high-level, safe mechanism for concurrent communication with guards and fairness built-in. It elegantly solves producer-consumer and similar problems by preventing invalid operations through condition guards and ensuring fair scheduling. Modern languages like Rust/Tokio and Go adapt similar concepts for concurrent programming.