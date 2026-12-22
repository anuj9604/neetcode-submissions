class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left, right = 0, len(matrix)-1
        rowy = None
        while left <= right:
            mid = left + ((right-left)//2)
            if matrix[mid][0] == target or matrix[mid][-1] == target:
                return True
            elif matrix[mid][0] < target < matrix[mid][-1]:
                rowy = mid
                break
            elif matrix[mid][0] > target:
                right = mid-1
            elif matrix[mid][0] < target and matrix[mid][-1] < target:
                left = mid+1
        
        if rowy is None:
            return False
        
        left, right = 0, len(matrix[rowy])-1
        while left <= right:
            mid = left + ((right - left)//2)
            if matrix[rowy][mid] == target:
                return True
            elif matrix[rowy][mid] < target:
                left = mid+1
            else:
                right = mid-1
        return False
