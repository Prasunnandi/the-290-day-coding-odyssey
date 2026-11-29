# Day 21: Matrix Generation & Counting in Sorted Grids

## 📌 Architectural Overview & Theme
Matrix traversals and generation tasks test strict boundary management, pointer coordinate invariants, and algorithmic dimensionality reduction.
Today focuses on three foundational paradigms:
1. **Clockwise Spiral Coordinate Invariants**: Generating a square matrix in spiral order by iteratively shrinking a 4-boundary bounding box ($top, bottom, left, right$).
2. **Dual-Diagonal Index Hashing**: Traversing primary ($mat[i][i]$) and secondary ($mat[i][n - 1 - i]$) diagonals in a single linear pass with odd-dimension center deduplication.
3. **Staircase Traversal on Monotonic 2D Grids**: Harnessing row-wise and column-wise non-increasing monotonicity to eliminate whole row/column intervals in $O(M + N)$ time instead of $O(M \times N)$.

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#59** | Spiral Matrix II | Medium | $O(N^2)$ | $O(1)$ aux | 4-Boundary Bounding Box Shrink |
| **#1572** | Matrix Diagonal Sum | Easy | $O(N)$ | $O(1)$ | Single-Pass Symmetric Diagonal Indexing |
| **#1351** | Count Negative Numbers in a Sorted Matrix | Easy | $O(M + N)$ | $O(1)$ | Staircase Monotonic S-Curve Elimination |

---

## 💡 Algorithmic Pattern Deep-Dive

### 1. Bounding Box Shrink Pattern (LC #59)
When filling an $N \times N$ grid, maintaining direction vectors (`dx, dy`) with visited sets introduces $O(N^2)$ auxiliary memory and branch mispredictions.
Instead, maintain 4 integer pointers:
- `top = 0`, `bottom = n - 1`
- `left = 0`, `right = n - 1`

Execute 4 contiguous sweeps per layer:
1. `col` from `left` to `right` at row `top`; then `top++`
2. `row` from `top` to `bottom` at col `right`; then `right--`
3. `col` from `right` down to `left` at row `bottom`; then `bottom--`
4. `row` from `bottom` down to `top` at col `left`; then `left++`

Loop terminates precisely when `num > n * n` or `top > bottom || left > right`.

### 2. Staircase Elimination on 2D Sorted Surfaces (LC #1351)
Because both rows and columns are sorted in non-increasing order:
- If `grid[r][c] < 0`, then every element to the right in the same row (`grid[r][c ... n - 1]`) is also negative because `grid[r][j] <= grid[r][c] < 0` for all `j >= c`.
- Thus, exactly `(n - c)` elements in row `r` are negative. We add `(n - c)` to our accumulator and decrement `r--` to inspect the row above.
- If `grid[r][c] >= 0`, no element to the left or above can be negative. We increment `c++` to move towards smaller numbers.
- Total step budget: at most $M$ upward moves and $N$ rightward moves $\implies O(M + N)$ time complexity.
