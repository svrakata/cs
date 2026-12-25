# Codility prep

## Goal

Pass a Codility-style algorithm test, in Python.

- **The test:** Codility, 3 tasks (easy / medium / hard) in 90 minutes, scored on correctness *and* performance against hidden tests.
- **Ready when:** I score 100% on Lesson 4–9 tasks, consistently, in about 30 minutes each. Don't book the test before then.
- **Rules:** solo, no outside resources. Practice in the Codility editor and debug with `print()` plus my own test inputs.
- **Why it matters beyond the test:** AI writes the code now, so the job is judging it: correctness, complexity, edge cases.

## Lessons

Priority: **4–9, 14, 15**. Timebox each task to 45 minutes, then take a hint and mark it for a redo.

- [ ] 1 Iterations: BinaryGap (80%, needs a redo, see log)
- [ ] 2 Arrays: CyclicRotation, OddOccurrencesInArray
- [ ] 3 Time Complexity: FrogJmp, PermMissingElem, TapeEquilibrium
- [ ] 4 Counting Elements: FrogRiverOne, PermCheck, MaxCounters, MissingInteger
- [ ] 5 Prefix Sums: PassingCars, CountDiv, GenomicRangeQuery, MinAvgTwoSlice
- [ ] 6 Sorting: Distinct, MaxProductOfThree, Triangle, NumberOfDiscIntersections
- [ ] 7 Stacks & Queues: Brackets, Fish, Nesting, StoneWall
- [ ] 8 Leader: Dominator, EquiLeader
- [ ] 9 Maximum Slice: MaxProfit, MaxSliceSum, MaxDoubleSliceSum
- [ ] 10 Prime & Composite: CountFactors, MinPerimeterRectangle, Peaks, Flags
- [ ] 11 Sieve: CountSemiprimes, CountNonDivisible
- [ ] 12 Euclidean: ChocolatesByNumbers, CommonPrimeDivisors
- [ ] 13 Fibonacci: Ladder, FibFrog
- [ ] 14 Binary Search: MinMaxDivision, NailingPlanks
- [ ] 15 Caterpillar: AbsDistinct, CountDistinctSlices, CountTriangles, MinAbsSumOfTwo
- [ ] 16 Greedy: MaxNonoverlappingSegments, TieRopes
- [ ] 17 Dynamic Programming: NumberSolitaire, MinAbsSum

## Log

### 2026-10-17: BinaryGap (Lesson 1)

**Result:** 80%, about 2 hours, written in JavaScript.

- **What went well:** planned it first as a state machine on a loop, read the constraints, and handled trailing zeros correctly (`32 → 0`).
- **The bug:** the zero counter only reset when a gap set a new max. When a gap was shorter than or equal to the best so far, its zeros carried into the next gap. `85` (`1010101`) returned 2 instead of 1, and `293` (`100100101`) returned 3 instead of 2. Wrong for 1158 of the N below 5000.
- **The fix:** every `1` closes a gap, so always do `best = max(best, cur); cur = 0`.
- **Where the time went:** I built binary conversion by hand (powers of 2, memo, recursion) instead of using `bin(N)` or `N & 1` / `N >>= 1`.
- **Gaps exposed:** bit operations, language built-ins, and testing my own code before calling it solved.
- **Redo:** in Python, with two versions (`bin()` and bit shifting), tests written first (`9→2, 529→4, 20→1, 15→0, 32→0, 1041→5, 85→1`), and a stress test of one version against the other.
