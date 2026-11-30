# Day 25: Phase 1 Grand Review — Hash Map & Array Mastery

## 📌 Architectural Overview & Theme
Day 25 represents the capstone and master review for **Phase 1: Arrays, Hashing & Prefix Sums**.
Over the past 25 days, we mastered contiguous prefix differences, frequency counting, Dutch National Flag partitioning, cyclic sorting, in-place index marking, coordinate hashing, and dimensional reduction.
Today tests the synthesis of these patterns against advanced constraints:
1. **Prefix Coordinate Alignment via Complementary Gap Hashing**: Finding the minimum cut line through a 2D brick wall by maximizing gap co-occurrence ($O(N)$ time).
2. **Greedy Monotonic Succession with Frequency Maps**: Partitioning multiset elements into consecutive straight runs via smallest-element invariant extraction ($O(N \log N)$ time).
3. **Bucket-Sort Value Range Hashing**: Solving proximal value-and-index constraints ($|i - j| \le k$ and $|nums[i] - nums[j]| \le t$) in strictly linear $O(N)$ time using discrete bucket quotient hashing without ordered self-balancing BST overhead.

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#554** | Brick Wall | Medium | $O(\text{Total Bricks})$ | $O(W)$ | Prefix Sum Gap Alignment Hashing |
| **#846** | Hand of Straights | Medium | $O(N \log N)$ | $O(N)$ | Monotonic Greedy Sequence Frequency Elimination |
| **#220** | Contains Duplicate III | Hard | $O(N)$ | $O(k)$ | Bucket Division Value-Range Hashing |

---

## 💡 Algorithmic Deep-Dive

### 1. Dual-Axis Complementary Hashing (LC #554)
A vertical line through a brick wall of height $H$ crosses $H$ rows.
At any row, the line either:
1. Passes through the interior of a brick (cutting it).
2. Passes through a vertical edge between two bricks (a "gap").
Therefore:
$$\text{Bricks Cut} = H - \text{Gaps Crossed}$$
To minimize cuts, we maximize gaps:
- Compute cumulative sums of brick widths in each row (excluding the terminal wall edge).
- Track frequency of each gap coordinate in a hash map $G[\text{pos}]++$.
- $\min(\text{Cuts}) = H - \max_{\text{pos}} G[\text{pos}]$.

### 2. Linear-Time Bucket Range Hashing (LC #220)
Given $|nums[i] - nums[j]| \le t$ within window $k$:
- Normalizing values into buckets of width $w = t + 1$:
  $$\text{bucket\_id}(x) = \lfloor x / w \rfloor$$
- Properties:
  1. Two numbers in the same bucket have difference $\le w - 1 = t$.
  2. Numbers in adjacent buckets ($	ext{bucket\_id} \pm 1$) may have difference $\le t$.
  3. Numbers $\ge 2$ buckets apart are guaranteed to differ by $> t$.
- In each step:
  - Check current bucket: if present $\implies$ return True.
  - Check left bucket ($	ext{id} - 1$): if present and $|x - \text{val}| \le t \implies$ return True.
  - Check right bucket ($	ext{id} + 1$): if present and $|x - \text{val}| \le t \implies$ return True.
  - Insert $x$ into bucket.
  - If window exceeds $k$, evict the bucket corresponding to $nums[i - k]$.
- Operates in $O(N)$ time instead of $O(N \log k)$ red-black tree (TreeSet) operations.
