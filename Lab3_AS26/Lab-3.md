# CSF302 Lab 03

## Q1: Matrix Multiplication - Strassen's vs Traditional

Multiply two square matrices (`n x n`) using two algorithms and compare their performance:
1. Traditional Method (triple nested loop, O(n³))
2. Strassen's Algorithm (divide and conquer, 7 multiplications per split)

![Q1 Code](Q1-code.png)

![Q1 Output](Q1Answer.png)

### Reflection

Both methods produced identical results for all tested sizes (2x2 to 128x128), confirming correctness. However, the traditional O(n³) method consistently outperformed Strassen's O(n^2.807) in this Python implementation, with the gap widening as n grew (128x128: 0.09s vs 2.6s). This happens because Strassen's asymptotic advantage only pays off once the multiplication savings outweigh the overhead of the extra additions, subtractions, and recursive calls, and that overhead dominates in interpreted Python at these sizes. In a lower level language with a larger recursion base case, Strassen's would eventually overtake traditional multiplication, but only at much larger n.

---

## Q2: Karatsuba's Algorithm for Large Integer Multiplication

Multiply two large integers using two algorithms and compare their performance:
1. Traditional Method (grade-school multiplication, O(n²))
2. Karatsuba's Algorithm (divide and conquer, 3 multiplications per split)

![Q2 Code](Q2-code.png)

![Q2 Output](Q2Answer.png)

### Reflection

Karatsuba's result matched grade school multiplication (and Python's native `int`) for every digit count tested, up to 1024 digits. As with Strassen's, the divide and conquer method was slower in practice (1024 digits: 0.13s traditional vs 0.74s Karatsuba). The same explanation applies here. Karatsuba reduces multiplications from 4 to 3 per split, but the string based add, subtract, and slice operations at each recursion level cost more in Python than they save. Its O(n^1.585) advantage over O(n²) would only show up at far larger digit counts than tested here.

---

## Q3: Binary Search vs Ternary Search (Menu-Driven Program)

Write a menu driven program to search for a key in a sorted array of `n` integers using Binary Search and Ternary Search, and analyze step/frequency counts.

![Q3 Code](Q3-code.png)

![Q3 Output 1](Q3-1.png)

![Q3 Output 2](Q3-2.png)

![Q3 Output 3](Q3-3.png)

![Q3 Output 4](Q3-4.png)

### Reflection

Binary search consistently required fewer comparisons than ternary search at every array size tested, with the gap staying at roughly 1.9x (for example, n = 100,000: 17 comparisons vs 33). This follows directly from the recurrences. Binary search's T(n) = T(n/2) + O(1) gives about log2(n) comparisons, while ternary search's T(n) = T(n/3) + O(1) gives a smaller depth, log3(n), but up to 3 comparisons per level, for a total of about 3 log3(n) comparisons. Since 3 log3(n) is approximately 1.89 times log2(n), ternary search ends up doing more total work despite shrinking the search space faster per step. This shows that the cost per level, not just the recursion depth, is what actually determines performance.