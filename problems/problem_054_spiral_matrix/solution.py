"""
Problem 54: Spiral Matrix
Difficulty: Medium
Category: Arrays & Strings

Given an m x n matrix, return all elements of the matrix in spiral order.
"""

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
        
        # Initialize boundaries
        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1
        result = []
        
        while top <= bottom and left <= right:
            # Traverse top row from left to right
            for i in range(left, right + 1):
                result.append(matrix[top][i])
            top += 1
            
            # Traverse right column from top to bottom
            for i in range(top, bottom + 1):
                result.append(matrix[i][right])
            right -= 1
            
            # Traverse bottom row from right to left
            if top <= bottom:
                for i in range(right, left - 1, -1):
                    result.append(matrix[bottom][i])
                bottom -= 1
            
            # Traverse left column from bottom to top
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    result.append(matrix[i][left])
                left += 1
        
        return result


# Alternative approach using direction vectors
class SolutionDirectional:
    def spiralOrder(self, matrix):
        """
        Alternative solution using direction vectors.
        This approach is more explicit about direction changes.
        """
        if not matrix:
            return []
        
        rows, cols = len(matrix), len(matrix[0])
        result = []
        
        # Direction vectors: right, down, left, up
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        direction_idx = 0
        
        # Current position and boundaries
        row = col = 0
        top, bottom = 0, rows - 1
        left, right = 0, cols - 1
        
        for _ in range(rows * cols):
            result.append(matrix[row][col])
            
            # Try to move in current direction
            next_row = row + directions[direction_idx][0]
            next_col = col + directions[direction_idx][1]
            
            # Check if we need to change direction
            if (next_row < top or next_row > bottom or 
                next_col < left or next_col > right):
                # Change direction
                direction_idx = (direction_idx + 1) % 4
                next_row = row + directions[direction_idx][0]
                next_col = col + directions[direction_idx][1]
                
                # Update boundaries
                if direction_idx == 1:  # Down
                    left += 1
                elif direction_idx == 2:  # Left
                    top += 1
                elif direction_idx == 3:  # Up
                    right -= 1
                else:  # Right
                    bottom -= 1
            
            row, col = next_row, next_col
        
        return result


# Recursive approach
class SolutionRecursive:
    def spiralOrder(self, matrix):
        """
        Recursive solution that processes the matrix layer by layer.
        """
        if not matrix:
            return []
        
        def spiral_layer(matrix, top, bottom, left, right):
            """Recursively process one layer of the matrix."""
            if top > bottom or left > right:
                return []
            
            result = []
            
            # Top row
            for i in range(left, right + 1):
                result.append(matrix[top][i])
            
            # Right column
            for i in range(top + 1, bottom + 1):
                result.append(matrix[i][right])
            
            # Bottom row (if different from top)
            if top != bottom:
                for i in range(right - 1, left - 1, -1):
                    result.append(matrix[bottom][i])
            
            # Left column (if different from right)
            if left != right:
                for i in range(bottom - 1, top, -1):
                    result.append(matrix[i][left])
            
            # Recursively process inner layer
            inner_result = spiral_layer(matrix, top + 1, bottom - 1, left + 1, right - 1)
            result.extend(inner_result)
            
            return result
        
        return spiral_layer(matrix, 0, len(matrix) - 1, 0, len(matrix[0]) - 1)


# Test the solution
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([[1,2,3],[4,5,6],[7,8,9]], [1,2,3,6,9,8,7,4,5]),
        ([[1,2,3,4],[5,6,7,8],[9,10,11,12]], [1,2,3,4,8,12,11,10,9,5,6,7]),
        ([[1,2,3,4]], [1,2,3,4]),
        ([[1],[2],[3],[4]], [1,2,3,4]),
        ([], []),
    ]
    
    solution = Solution()
    
    for i, (matrix, expected) in enumerate(test_cases):
        result = solution.spiralOrder(matrix)
        status = "✅ PASS" if result == expected else "❌ FAIL"
        print(f"Test Case {i+1}: {status}")
        print(f"Input: {matrix}")
        print(f"Expected: {expected}")
        print(f"Got: {result}")
        print(f"Match: {result == expected}")
        print("-" * 50)
