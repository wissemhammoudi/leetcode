# Problem 54: Spiral Matrix

**Difficulty**: Medium  
**Category**: Arrays & Strings  
**Companies**: Various tech companies  
**Acceptance Rate**: 54.6%

**LeetCode Link**: [54. Spiral Matrix](https://leetcode.com/problems/spiral-matrix/)

## Problem Statement

Given an `m x n` matrix, return all elements of the matrix in spiral order.

### Examples

**Example 1:**
```
Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
Output: [1,2,3,6,9,8,7,4,5]
```

**Example 2:**
```
Input: matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
Output: [1,2,3,4,8,12,11,10,9,5,6,7]
```

### Constraints

- `m == matrix.length`
- `n == matrix[i].length`
- `1 <= m, n <= 10`
- `-100 <= matrix[i][j] <= 100`

##  My Thinking Process

### Initial Thoughts
When I first saw this problem, I thought about how to simulate the spiral movement. The key insight came when I visualized the matrix as layers that we peel off one by one, like an onion.

### Breaking Down the Problem
1. **Visualization**: I drew out the spiral path on paper to understand the pattern
2. **Pattern Recognition**: I noticed we always go: right → down → left → up → repeat
3. **Boundary Concept**: The idea of using four boundaries (top, bottom, left, right) came naturally
4. **Shrinking Boundaries**: After each traversal, we shrink the corresponding boundary



##  Solution Approach

### Intuition
The key insight is to simulate the spiral traversal by going boundary by boundary and moving inwards. We need to:
1. Traverse the top row from left to right
2. Traverse the right column from top to bottom
3. Traverse the bottom row from right to left
4. Traverse the left column from bottom to top
5. Move inwards and repeat

### Algorithm Steps
1. **Initialize boundaries**: Set `top`, `bottom`, `left`, `right` pointers
2. **Spiral traversal loop**: While `top <= bottom` and `left <= right`:
   - Traverse top row: `left` to `right`, then increment `top`
   - Traverse right column: `top` to `bottom`, then decrement `right`
   - Traverse bottom row: `right` to `left`, then decrement `bottom`
   - Traverse left column: `bottom` to `top`, then increment `left`
3. **Handle edge cases**: Check if boundaries are still valid before each traversal


##  Complete Solution Code

```python
class Solution:
    def spiralOrder(self, matrix):
        """
        Traverse the matrix in spiral order.
        
        Args:
            matrix: List[List[int]] - The input matrix
            
        Returns:
            List[int] - Elements in spiral order
        """
        if not matrix:
            return []
        
        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1
        result = []
        
        while top <= bottom and left <= right:
            for i in range(left, right + 1):
                result.append(matrix[top][i])
            top += 1
            
            for i in range(top, bottom + 1):
                result.append(matrix[i][right])
            right -= 1
            
            if top <= bottom:
                for i in range(right, left - 1, -1):
                    result.append(matrix[bottom][i])
                bottom -= 1
            
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    result.append(matrix[i][left])
                left += 1
        
        return result
```

-

