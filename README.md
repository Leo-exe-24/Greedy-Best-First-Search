# Greedy Best-First Search

## Overview

This project demonstrates the implementation of the **Greedy Best-First Search** algorithm using Python.

Greedy Best-First Search uses a **heuristic value** to decide which node to explore next. It chooses the node that appears closest to the goal, without considering the cost already spent to reach that node.

Because of this, Greedy Search can find a path quickly, but the path it finds is not always the cheapest one.

---

## Problem Statement

The graph used in this problem represents a travel route from **S** to **G**.

The road costs are:

* S → A = 2
* S → B = 1
* A → G = 10
* B → G = 4

The heuristic values are:

* h(S) = 4
* h(A) = 2
* h(B) = 3
* h(G) = 0

The objective is to find a path from **S** to **G** using Greedy Best-First Search.

---

## State Representation

The graph is represented using a Python dictionary.

```python
graph = {
    'S': [('A', 2), ('B', 1)],
    'A': [('G', 10)],
    'B': [('G', 4)],
    'G': []
}
```

Each connection is stored as:

```python
(neighbour, cost)
```

The heuristic values are stored separately:

```python
h = {
    'S': 4,
    'A': 2,
    'B': 3,
    'G': 0
}
```

The value of `h` represents the estimated remaining distance to the goal.

---

## How It Works

The search starts from **S**.

From S, there are two possible nodes:

```text
A → h(A) = 2
B → h(B) = 3
```

Since A has the smaller heuristic value, Greedy chooses A first.

It then reaches G through:

```text
S → A → G
```

The actual cost of this path is:

```text
2 + 10 = 12
```

There is another path:

```text
S → B → G
```

with a cost of:

```text
1 + 4 = 5
```

Greedy still chooses the path through A because it only looks at the heuristic value when deciding what to expand.

---

## Python Concepts Used

This project uses:

* Functions
* Dictionaries
* Lists
* Tuples
* `for` loops
* `while` loops
* Conditional statements
* `sort()` function
* `sum()` function
* `zip()` function

---

## Search Algorithm

Greedy Best-First Search always chooses the node with the **smallest heuristic value `h(n)`**.

It does not consider the cost already spent to reach that node.

This is the main difference between Greedy Search and Uniform Cost Search.

```text
UCS     → considers cost already spent
Greedy  → considers estimated cost remaining
```

Because Greedy ignores the cost already spent, it does not always find the cheapest path.

---

## Sample Output

```text
Greedy path : ['S', 'A', 'G']
Actual cost : 12
```

The cheapest path is actually:

```text
S → B → G
```

with a total cost of **5**.

---

## Screenshots

---

### Program Output

The final output produced by the program.

<img width="412" height="117" alt="image" src="https://github.com/user-attachments/assets/e212d968-5dfd-45f3-ba7a-5c91cf70786c" />


---

## Key Takeaways

Working on this problem helped me understand:

* How heuristic values are used in search.
* How Greedy Best-First Search selects the next node.
* The difference between actual path cost and heuristic value.
* Why Greedy Search does not always give the cheapest path.
* How Python dictionaries, lists and tuples can be used to represent a search problem.

---

## Conclusion

Greedy Best-First Search is a simple way of guiding a search towards a goal using a heuristic. In this problem, it chooses `S → A → G` because A has a smaller heuristic value than B. However, that path costs 12, while `S → B → G` costs only 5. This shows that Greedy Search can find a solution without necessarily finding the optimal one.

---

## Author

**Mohammad Liyakat Ali**

M.Tech Computer Science and Engineering

Amrita Vishwa Vidyapeetham
