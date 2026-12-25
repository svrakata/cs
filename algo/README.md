# Algo preparation

Data structures and algorithms from scratch, in Python. The aim is depth: for each topic, understand why it works, implement it yourself, and prove its complexity before reaching for the standard library.

## How each module works

1. **Theory**: what problem it solves, the core idea, invariants, and complexity (time and space, best, average and worst case).
2. **Implement from scratch**: no `sorted`, `heapq` or `bisect` until you've built your own version once.
3. **Test it**: edge cases (empty input, a single element, duplicates, negatives, very large input), plus a brute-force solution to compare against.
4. **Practice**: solve problems that use the pattern, easy to hard.
5. **Notes**: a short `NOTES.md` per module covering the key insight, common pitfalls and when to use it.

Mark a box once its topic is implemented, tested and practiced.

---

## Phase 1: Foundations

### 00. Workflow & Python for DSA
- [ ] Python data model: list, tuple, dict, set, and what each operation really costs
- [ ] `collections` (deque, Counter, defaultdict), `itertools`, `functools.cache`
- [ ] Recursion limit, mutable default arguments, shallow vs deep copy
- [ ] Problem-solving framework: clarify, examples, brute force, optimize, code, test
- [ ] Test harness: `pytest`, plus random testing against a brute-force solution

### 01. Complexity analysis
- [ ] Big-O, Big-Ω, Big-Θ: formal definitions and intuition
- [ ] Counting operations: loops, nested loops, logarithmic loops
- [ ] Space complexity, including the recursion stack
- [ ] Best, average and worst case
- [ ] Amortized analysis: why dynamic array append is O(1)
- [ ] Recurrences: substitution, recursion tree, Master theorem

### 02. Math toolkit
- [ ] Logarithms, arithmetic and geometric series
- [ ] Modular arithmetic and fast exponentiation (`pow(a, b, m)` by hand)
- [ ] GCD/LCM (Euclid), extended Euclid
- [ ] Primes: trial division, Sieve of Eratosthenes, factorization
- [ ] Combinatorics: permutations, combinations, Pascal's triangle
- [ ] Bit manipulation: masks, `x & (x-1)`, XOR tricks, counting bits, subsets as bitmasks

---

## Phase 2: Linear structures

### 03. Arrays & strings
- [ ] Static vs dynamic arrays (build your own resizable array)
- [ ] Prefix sums (1D and 2D), difference arrays
- [ ] Two pointers (opposite ends, same direction)
- [ ] Sliding window (fixed and variable size)
- [ ] Kadane's algorithm (maximum subarray)
- [ ] In-place tricks: rotation, Dutch national flag, cyclic sort
- [ ] Matrix traversal: spiral, rotate, search in a sorted matrix

### 04. Hashing
- [ ] How hash tables work: hash functions, load factor, resizing
- [ ] Collision resolution: chaining vs open addressing (build both)
- [ ] Patterns: frequency counting, two-sum, grouping, prefix sum + hashmap
- [ ] Rolling hash (also used in the string algorithms module)

### 05. Linked lists
- [ ] Singly and doubly linked lists from scratch
- [ ] Reversal (iterative and recursive), merging, splitting
- [ ] Fast/slow pointers: middle node, Floyd's cycle detection and cycle start
- [ ] Sentinel/dummy nodes
- [ ] LRU cache (hashmap + doubly linked list)

### 06. Stacks & queues
- [ ] Stack and queue from scratch; a queue built from two stacks
- [ ] Circular buffer, deque
- [ ] Balanced parentheses, expression evaluation (infix to postfix)
- [ ] Monotonic stack: next greater element, largest rectangle in a histogram
- [ ] Monotonic deque: sliding window maximum

---

## Phase 3: Core techniques

### 07. Recursion & backtracking
- [ ] Thinking recursively: base case, trust the recursive call, call-stack mechanics
- [ ] Subsets, permutations, combinations
- [ ] N-Queens, Sudoku solver, word search
- [ ] Pruning and the shape of the state space tree
- [ ] Converting recursion to iteration with an explicit stack

### 08. Sorting
- [ ] Elementary sorts: bubble, selection, insertion (and when insertion sort wins)
- [ ] Merge sort: top-down, bottom-up, counting inversions
- [ ] Quick sort: Lomuto vs Hoare partitioning, randomized pivot, 3-way partition
- [ ] Heap sort
- [ ] Non-comparison sorts: counting, radix, bucket
- [ ] Stability, in-place sorting, the Ω(n log n) lower bound for comparison sorts
- [ ] Quickselect (k-th element), with average and worst case
- [ ] Custom comparators and how Timsort works (overview)

### 09. Binary search
- [ ] Classic binary search, with invariants and off-by-one discipline
- [ ] Lower and upper bound (build your own `bisect_left` and `bisect_right`)
- [ ] Rotated arrays, peak finding
- [ ] Binary search on the answer (minimize the max, capacity problems)
- [ ] Binary search over real numbers

### 10. Divide & conquer
- [ ] Pattern: split, solve, combine
- [ ] Applying the Master theorem
- [ ] Closest pair of points
- [ ] Karatsuba multiplication
- [ ] Majority element, maximum subarray (D&C version)

### 11. Greedy
- [ ] Proving greedy correct: exchange argument, "greedy stays ahead"
- [ ] Interval scheduling, merging intervals, meeting rooms
- [ ] Jump game, gas station, task scheduling
- [ ] Huffman coding
- [ ] When greedy fails, with counterexamples (coin change with arbitrary coins)

---

## Phase 4: Trees

### 12. Binary trees
- [ ] Representations: nodes and pointers, array-based
- [ ] Traversals: pre-, in- and post-order (recursive and iterative), level order (BFS)
- [ ] Morris traversal (O(1) space)
- [ ] Height, diameter, balanced check, maximum path sum
- [ ] Lowest common ancestor
- [ ] Building a tree from traversals; serialize and deserialize

### 13. Binary search trees & balanced trees
- [ ] BST insert, search and delete (all three delete cases)
- [ ] Validate a BST, k-th smallest element, inorder successor
- [ ] Why BSTs degenerate, and why balance matters
- [ ] AVL trees: rotations (implement them)
- [ ] Red-black trees: invariants and intuition
- [ ] B-trees: concept, and why databases use them
- [ ] Treap or skip list (randomized balancing)

### 14. Heaps & priority queues
- [ ] Binary heap from scratch: sift up and sift down
- [ ] Heapify in O(n): understand the proof
- [ ] Top-K, K-th largest, merging K sorted lists
- [ ] Two heaps: running median
- [ ] Indexed priority queue / decrease-key (needed for Dijkstra)

### 15. Tries & string algorithms
- [ ] Trie: insert, search, prefix search, delete
- [ ] Word search II, autocomplete
- [ ] KMP (prefix function)
- [ ] Z-algorithm
- [ ] Rabin-Karp (rolling hash)
- [ ] Manacher's algorithm (longest palindromic substring)
- [ ] Suffix arrays: concept and an O(n log n) construction

---

## Phase 5: Graphs

### 16. Graph fundamentals
- [ ] Representations: adjacency list, adjacency matrix, edge list, implicit grids
- [ ] BFS (shortest path in unweighted graphs), multi-source BFS
- [ ] DFS (recursive and iterative), discovery and finish times
- [ ] Connected components, flood fill, counting islands
- [ ] Bipartite check (two-coloring)
- [ ] Cycle detection in directed and undirected graphs
- [ ] Topological sort: Kahn's algorithm and DFS-based

### 17. Shortest paths
- [ ] Dijkstra (with a heap), and why it fails with negative edges
- [ ] Bellman-Ford, detecting negative cycles
- [ ] Floyd-Warshall (all pairs)
- [ ] 0-1 BFS
- [ ] Shortest paths in a DAG (via topological order)
- [ ] A* search (heuristics, admissibility)

### 18. Union-Find & minimum spanning trees
- [ ] Disjoint set union: union by rank or size, path compression
- [ ] Inverse Ackermann complexity (intuition)
- [ ] Kruskal's algorithm
- [ ] Prim's algorithm
- [ ] Cut property, cycle property

### 19. Advanced graphs
- [ ] Strongly connected components: Kosaraju, Tarjan
- [ ] Bridges and articulation points
- [ ] Eulerian path and circuit (Hierholzer)
- [ ] Max flow: Ford-Fulkerson, Edmonds-Karp, the min-cut theorem
- [ ] Bipartite matching

---

## Phase 6: Dynamic programming

### 20. DP fundamentals
- [ ] Overlapping subproblems and optimal substructure
- [ ] Memoization (top-down) vs tabulation (bottom-up)
- [ ] Defining state and transitions, then the base cases
- [ ] Space optimization (rolling arrays)
- [ ] Reconstructing the solution, not just its value
- [ ] 1D problems: Fibonacci, climbing stairs, house robber, decode ways

### 21. Classic DP patterns
- [ ] Knapsack: 0/1, unbounded, bounded; subset sum, coin change
- [ ] Sequences: LIS (O(n²) and O(n log n)), LCS, edit distance
- [ ] Grid DP: unique paths, minimum path sum
- [ ] Interval DP: matrix chain multiplication, burst balloons, palindrome partitioning
- [ ] DP on strings: regex and wildcard matching, distinct subsequences
- [ ] State machine DP: stock buy/sell variants

### 22. Advanced DP
- [ ] DP on trees (rerooting, independent set on a tree)
- [ ] Bitmask DP (traveling salesman, assignment problems)
- [ ] Digit DP
- [ ] DP on DAGs, and the link between DP and shortest paths
- [ ] Optimizations: monotonic queue optimization, convex hull trick (overview)

---

## Phase 7: Advanced structures & theory

### 23. Range query structures
- [ ] Sparse table (static RMQ in O(1))
- [ ] Fenwick tree (Binary Indexed Tree)
- [ ] Segment tree: point update, range query
- [ ] Segment tree with lazy propagation (range update)
- [ ] Square-root decomposition, Mo's algorithm (overview)

### 24. Computational geometry (light)
- [ ] Cross product and orientation tests
- [ ] Segment intersection
- [ ] Convex hull (Graham scan or monotone chain)
- [ ] Sweep line technique

### 25. Complexity theory
- [ ] P, NP, NP-complete, NP-hard
- [ ] Reductions: proving a problem hard
- [ ] Classic NP-complete problems: SAT, vertex cover, clique, Hamiltonian path, subset sum
- [ ] Coping with hardness: approximation, heuristics, pseudo-polynomial algorithms
- [ ] Randomized algorithms: Las Vegas vs Monte Carlo, reservoir sampling

---

## Phase 8: Consolidation

### 26. Patterns review & mock interviews
- [ ] Pattern map: given problem signals, which technique applies
- [ ] Timed problem sets that mix topics
- [ ] Mock interviews: talk through your approach, then code under time pressure
- [ ] Revisit weak modules (track them below)

---

## Resources

- **Books:** *Introduction to Algorithms* (CLRS) as the reference; *Algorithm Design Manual* (Skiena) for intuition; *Competitive Programmer's Handbook* (Laaksonen, free PDF)
- **Visualizers:** visualgo.net, cs.usfca.edu/~galles/visualization
- **Practice:** LeetCode, NeetCode 150 roadmap, CSES Problem Set, Codeforces
- **Courses:** MIT 6.006 and 6.046 (OCW), Princeton Algorithms (Sedgewick)

## Weak spots / revisit list

<!-- add topics here when they don't stick -->
